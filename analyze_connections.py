#!/usr/bin/env python3
"""
Analyze zone connectivity in TempusMUD world files.
Creates a comprehensive map showing all zones and their interconnections.
"""

import os
import re
from collections import defaultdict

def parse_room(lines, start_idx):
    """Parse a single room from world file lines."""
    room = {
        'vnum': None,
        'name': '',
        'exits': []
    }
    
    i = start_idx
    if i >= len(lines):
        return None, i
    
    # Get vnum
    match = re.match(r'^#(\d+)', lines[i])
    if not match:
        return None, i
    room['vnum'] = int(match.group(1))
    i += 1
    
    # Get name (ends with ~)
    name_lines = []
    while i < len(lines) and '~' not in lines[i]:
        name_lines.append(lines[i])
        i += 1
    if i < len(lines):
        name_lines.append(lines[i].split('~')[0])
        room['name'] = ' '.join(name_lines).strip()
        i += 1
    
    # Skip description (ends with ~)
    while i < len(lines) and '~' not in lines[i]:
        i += 1
    if i < len(lines):
        i += 1  # Skip the ~ line
    
    # Skip zone/flags line
    if i < len(lines):
        i += 1
    
    # Parse exits
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith('D'):  # Direction
            direction = line[1]
            # Skip description (ends with ~)
            i += 1
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1  # Skip the ~ line
            
            # Skip keywords (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1  # Skip the ~ line
            
            # Get exit data (door type, key, destination)
            if i < len(lines):
                parts = lines[i].strip().split()
                if len(parts) >= 3:
                    dest_vnum = int(parts[2])
                    room['exits'].append({
                        'dir': direction,
                        'to': dest_vnum
                    })
                i += 1
        elif line.startswith('E'):  # Extra description
            i += 1
            # Skip keywords (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1
            # Skip description (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1
        elif line.startswith('S'):  # End of room
            i += 1
            break
        else:
            i += 1
    
    return room, i

def parse_wld_file(filepath):
    """Parse a .wld file and return list of rooms."""
    rooms = []
    with open(filepath, 'r', encoding='latin-1') as f:
        lines = f.readlines()
    
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith('#'):
            room, i = parse_room(lines, i)
            if room:
                rooms.append(room)
        else:
            i += 1
    
    return rooms

def get_zone_number(vnum):
    """Get zone number from room vnum using zone*100 formula."""
    return vnum // 100

def main():
    wld_dir = 'sample_lib/world/wld'
    
    # Parse all world files
    all_rooms = {}
    zone_rooms = defaultdict(list)
    
    for filename in sorted(os.listdir(wld_dir)):
        if filename.endswith('.wld'):
            filepath = os.path.join(wld_dir, filename)
            print(f"Parsing {filename}...")
            rooms = parse_wld_file(filepath)
            for room in rooms:
                vnum = room['vnum']
                all_rooms[vnum] = room
                zone_num = get_zone_number(vnum)
                zone_rooms[zone_num].append(room)
    
    print(f"\nTotal rooms parsed: {len(all_rooms)}")
    print(f"Total zones: {len(zone_rooms)}")
    
    # Analyze connections
    zone_connections = defaultdict(set)
    zone_names = {}
    
    # Get zone names from .zon files
    zon_dir = 'sample_lib/world/zon'
    for filename in os.listdir(zon_dir):
        if filename.endswith('.zon'):
            zone_num = int(filename.replace('.zon', ''))
            filepath = os.path.join(zon_dir, filename)
            with open(filepath, 'r', encoding='latin-1') as f:
                lines = f.readlines()
                if len(lines) >= 2:
                    zone_names[zone_num] = lines[1].split('~')[0].strip()
    
    # Find inter-zone connections
    for vnum, room in all_rooms.items():
        from_zone = get_zone_number(vnum)
        for exit_info in room['exits']:
            to_vnum = exit_info['to']
            to_zone = get_zone_number(to_vnum)
            if from_zone != to_zone:
                zone_connections[from_zone].add(to_zone)
    
    # Output connection map
    print("\n" + "="*80)
    print("ZONE CONNECTION MAP")
    print("="*80)
    
    connected_zones = set()
    for zone_num in sorted(zone_names.keys()):
        if zone_num in zone_rooms:
            name = zone_names.get(zone_num, f"Zone {zone_num}")
            room_count = len(zone_rooms[zone_num])
            connections = sorted(zone_connections[zone_num])
            
            print(f"\nZone {zone_num}: {name}")
            print(f"  Rooms: {room_count} (vnums {zone_num*100}-{zone_num*100+99})")
            
            if connections:
                connected_zones.add(zone_num)
                for conn_zone in connections:
                    connected_zones.add(conn_zone)
                conn_list = ', '.join([f'{z} ({zone_names.get(z, "Unknown")})' for z in connections])
                print(f"  Connects to: {conn_list}")
            else:
                print(f"  Connects to: NONE (Possibly orphaned!)")
    
    # Find orphaned zones
    print("\n" + "="*80)
    print("ORPHANED ZONES (no connections to/from other zones)")
    print("="*80)
    
    all_zone_nums = set(zone_rooms.keys())
    orphaned = all_zone_nums - connected_zones
    
    if orphaned:
        for zone_num in sorted(orphaned):
            name = zone_names.get(zone_num, f"Zone {zone_num}")
            room_count = len(zone_rooms[zone_num])
            print(f"  Zone {zone_num}: {name} ({room_count} rooms)")
    else:
        print("  None - all zones are connected!")
    
    # Create detailed connection graph
    print("\n" + "="*80)
    print("ZONE CONNECTIVITY GRAPH")
    print("="*80)
    print("\nThis shows which zones connect to which (bidirectional):\n")
    
    # Build bidirectional graph
    graph = defaultdict(set)
    for from_zone, to_zones in zone_connections.items():
        for to_zone in to_zones:
            graph[from_zone].add(to_zone)
            graph[to_zone].add(from_zone)
    
    # Print as adjacency list
    for zone_num in sorted(zone_names.keys()):
        if zone_num in graph or zone_num in zone_rooms:
            name = zone_names.get(zone_num, f"Zone {zone_num}")
            if zone_num in graph:
                connections = sorted(graph[zone_num])
                conn_str = ", ".join([f"{z}" for z in connections])
                print(f"  {zone_num:3d} ({name:30s}) <-> [{conn_str}]")
            elif zone_num in zone_rooms:
                print(f"  {zone_num:3d} ({name:30s}) <-> [ORPHANED]")

if __name__ == '__main__':
    main()
