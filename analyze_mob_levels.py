#!/usr/bin/env python3
"""
Analyze mob levels across all zones in TempusMUD.
Calculates average level and identifies highest level mob per zone.
"""

import os
import re
from collections import defaultdict

def parse_mob_file(filepath):
    """Parse a .mob file and return list of mobs with their levels."""
    mobs = []
    with open(filepath, 'r', encoding='latin-1') as f:
        lines = f.readlines()
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith('#'):
            # Get mob vnum
            vnum_match = re.match(r'#(\d+)', line)
            if not vnum_match:
                i += 1
                continue
            
            vnum = int(vnum_match.group(1))
            mob = {'vnum': vnum, 'name': '', 'level': 0}
            
            i += 1
            # Get alias/keywords (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1  # Skip ~
            
            # Get short description (ends with ~)
            name_lines = []
            while i < len(lines) and '~' not in lines[i]:
                name_lines.append(lines[i].strip())
                i += 1
            if i < len(lines):
                name_lines.append(lines[i].split('~')[0].strip())
                mob['name'] = ' '.join(name_lines)
                i += 1
            
            # Get long description (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1  # Skip ~
            
            # Get detailed description (ends with ~)
            while i < len(lines) and '~' not in lines[i]:
                i += 1
            if i < len(lines):
                i += 1  # Skip ~
            
            # Get data line with flags (7 fields in TempusMUD format)
            if i < len(lines):
                data_line = lines[i].strip()
                i += 1
            
            # Get numeric stats line (contains level)
            if i < len(lines):
                stats_line = lines[i].strip()
                parts = stats_line.split()
                if len(parts) >= 3:
                    # Level is typically the first number in stats line
                    try:
                        mob['level'] = int(parts[0])
                    except ValueError:
                        pass
                i += 1
            
            # Skip remaining lines until next mob or S
            while i < len(lines) and not lines[i].strip().startswith('#') and not lines[i].strip().startswith('$'):
                if lines[i].strip().startswith('S'):
                    i += 1
                    break
                i += 1
            
            if mob['level'] > 0:
                mobs.append(mob)
        else:
            i += 1
    
    return mobs

def get_zone_number(vnum):
    """Get zone number from mob vnum using zone*100 formula."""
    return vnum // 100

def main():
    mob_dir = 'sample_lib/world/mob'
    
    # Parse all mob files
    all_mobs = []
    zone_mobs = defaultdict(list)
    
    print("Parsing mob files...")
    for filename in sorted(os.listdir(mob_dir)):
        if filename.endswith('.mob'):
            filepath = os.path.join(mob_dir, filename)
            print(f"  {filename}...", end='')
            mobs = parse_mob_file(filepath)
            print(f" {len(mobs)} mobs")
            for mob in mobs:
                all_mobs.append(mob)
                zone_num = get_zone_number(mob['vnum'])
                zone_mobs[zone_num].append(mob)
    
    print(f"\nTotal mobs parsed: {len(all_mobs)}")
    print(f"Zones with mobs: {len(zone_mobs)}")
    
    # Get zone names
    zone_names = {}
    zon_dir = 'sample_lib/world/zon'
    for filename in os.listdir(zon_dir):
        if filename.endswith('.zon'):
            zone_num = int(filename.replace('.zon', ''))
            filepath = os.path.join(zon_dir, filename)
            with open(filepath, 'r', encoding='latin-1') as f:
                lines = f.readlines()
                if len(lines) >= 2:
                    zone_names[zone_num] = lines[1].split('~')[0].strip()
    
    # Calculate statistics
    print("\n" + "="*80)
    print("MOB LEVEL ANALYSIS BY ZONE")
    print("="*80)
    
    zone_stats = []
    for zone_num in sorted(zone_mobs.keys()):
        mobs = zone_mobs[zone_num]
        if not mobs:
            continue
        
        levels = [m['level'] for m in mobs if m['level'] > 0]
        if not levels:
            continue
        
        avg_level = sum(levels) / len(levels)
        min_level = min(levels)
        max_level = max(levels)
        
        # Find highest level mob(s)
        max_mobs = [m for m in mobs if m['level'] == max_level]
        
        zone_name = zone_names.get(zone_num, f"Zone {zone_num}")
        
        stats = {
            'zone_num': zone_num,
            'zone_name': zone_name,
            'mob_count': len(mobs),
            'avg_level': avg_level,
            'min_level': min_level,
            'max_level': max_level,
            'max_mobs': max_mobs
        }
        zone_stats.append(stats)
        
        print(f"\nZone {zone_num}: {zone_name}")
        print(f"  Total mobs: {len(mobs)}")
        print(f"  Level range: {min_level} - {max_level}")
        print(f"  Average level: {avg_level:.1f}")
        print(f"  Highest level mob(s):")
        for mob in max_mobs[:3]:  # Show up to 3 highest
            print(f"    #{mob['vnum']} - {mob['name']} (Level {mob['level']})")
        if len(max_mobs) > 3:
            print(f"    ... and {len(max_mobs)-3} more at level {max_level}")
    
    # Sort by average level
    print("\n" + "="*80)
    print("ZONES SORTED BY DIFFICULTY (Average Level)")
    print("="*80)
    
    zone_stats.sort(key=lambda x: x['avg_level'])
    
    for i, stats in enumerate(zone_stats, 1):
        difficulty = "Beginner" if stats['avg_level'] < 5 else \
                    "Easy" if stats['avg_level'] < 10 else \
                    "Medium" if stats['avg_level'] < 15 else \
                    "Hard" if stats['avg_level'] < 20 else \
                    "Very Hard" if stats['avg_level'] < 25 else "Expert"
        
        print(f"{i:2d}. Zone {stats['zone_num']:3d} ({stats['zone_name']:30s}) "
              f"Avg: {stats['avg_level']:5.1f}  Range: {stats['min_level']:2d}-{stats['max_level']:2d}  "
              f"[{difficulty}]")
    
    # Generate markdown report
    print("\n" + "="*80)
    print("Generating MOB_LEVELS.md report...")
    print("="*80)
    
    with open('MOB_LEVELS.md', 'w') as f:
        f.write("# TempusMUD Mob Level Guide\n\n")
        f.write("Complete analysis of mob levels across all zones.\n\n")
        f.write(f"**Analysis Date:** January 14, 2026  \n")
        f.write(f"**Total Mobs:** {len(all_mobs)}  \n")
        f.write(f"**Zones with Mobs:** {len(zone_mobs)}  \n\n")
        
        f.write("---\n\n")
        f.write("## Quick Reference: Zone Difficulty\n\n")
        f.write("| Rank | Zone | Name | Avg Level | Range | Difficulty |\n")
        f.write("|------|------|------|-----------|-------|------------|\n")
        
        for i, stats in enumerate(zone_stats, 1):
            difficulty = "Beginner" if stats['avg_level'] < 5 else \
                        "Easy" if stats['avg_level'] < 10 else \
                        "Medium" if stats['avg_level'] < 15 else \
                        "Hard" if stats['avg_level'] < 20 else \
                        "Very Hard" if stats['avg_level'] < 25 else "Expert"
            
            f.write(f"| {i} | {stats['zone_num']} | {stats['zone_name']} | "
                   f"{stats['avg_level']:.1f} | {stats['min_level']}-{stats['max_level']} | "
                   f"{difficulty} |\n")
        
        f.write("\n---\n\n")
        f.write("## Detailed Zone Analysis\n\n")
        
        # Re-sort by zone number for detailed listing
        zone_stats.sort(key=lambda x: x['zone_num'])
        
        for stats in zone_stats:
            f.write(f"### Zone {stats['zone_num']}: {stats['zone_name']}\n\n")
            f.write(f"**Statistics:**\n")
            f.write(f"- Total mobs: {stats['mob_count']}\n")
            f.write(f"- Average level: {stats['avg_level']:.1f}\n")
            f.write(f"- Level range: {stats['min_level']} - {stats['max_level']}\n")
            
            difficulty = "🟢 Beginner" if stats['avg_level'] < 5 else \
                        "🟢 Easy" if stats['avg_level'] < 10 else \
                        "🟡 Medium" if stats['avg_level'] < 15 else \
                        "🟠 Hard" if stats['avg_level'] < 20 else \
                        "🔴 Very Hard" if stats['avg_level'] < 25 else "⚫ Expert"
            f.write(f"- Difficulty: {difficulty}\n\n")
            
            f.write(f"**Highest Level Mob(s):**\n")
            for mob in stats['max_mobs'][:5]:
                f.write(f"- `#{mob['vnum']}` **{mob['name']}** (Level {mob['level']})\n")
            if len(stats['max_mobs']) > 5:
                f.write(f"- *(and {len(stats['max_mobs'])-5} more at level {stats['max_level']})*\n")
            
            f.write("\n---\n\n")
        
        f.write("## Difficulty Categories\n\n")
        f.write("**Beginner** (Avg < 5): New players, levels 1-5  \n")
        f.write("**Easy** (Avg 5-10): Low level players, levels 5-10  \n")
        f.write("**Medium** (Avg 10-15): Mid-level players, levels 10-15  \n")
        f.write("**Hard** (Avg 15-20): Experienced players, levels 15-20  \n")
        f.write("**Very Hard** (Avg 20-25): High level players, levels 20-25  \n")
        f.write("**Expert** (Avg 25+): Expert players, levels 25+  \n\n")
        
        f.write("---\n\n")
        f.write("## Recommended Progression\n\n")
        
        # Group by difficulty
        by_difficulty = defaultdict(list)
        for stats in zone_stats:
            if stats['avg_level'] < 5:
                by_difficulty['Beginner'].append(stats)
            elif stats['avg_level'] < 10:
                by_difficulty['Easy'].append(stats)
            elif stats['avg_level'] < 15:
                by_difficulty['Medium'].append(stats)
            elif stats['avg_level'] < 20:
                by_difficulty['Hard'].append(stats)
            elif stats['avg_level'] < 25:
                by_difficulty['Very Hard'].append(stats)
            else:
                by_difficulty['Expert'].append(stats)
        
        f.write("### 🟢 Beginner Zones (Levels 1-5)\n")
        if 'Beginner' in by_difficulty:
            for stats in by_difficulty['Beginner']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No beginner zones found\n")
        f.write("\n")
        
        f.write("### 🟢 Easy Zones (Levels 5-10)\n")
        if 'Easy' in by_difficulty:
            for stats in by_difficulty['Easy']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No easy zones found\n")
        f.write("\n")
        
        f.write("### 🟡 Medium Zones (Levels 10-15)\n")
        if 'Medium' in by_difficulty:
            for stats in by_difficulty['Medium']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No medium zones found\n")
        f.write("\n")
        
        f.write("### 🟠 Hard Zones (Levels 15-20)\n")
        if 'Hard' in by_difficulty:
            for stats in by_difficulty['Hard']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No hard zones found\n")
        f.write("\n")
        
        f.write("### 🔴 Very Hard Zones (Levels 20-25)\n")
        if 'Very Hard' in by_difficulty:
            for stats in by_difficulty['Very Hard']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No very hard zones found\n")
        f.write("\n")
        
        f.write("### ⚫ Expert Zones (Levels 25+)\n")
        if 'Expert' in by_difficulty:
            for stats in by_difficulty['Expert']:
                f.write(f"- Zone {stats['zone_num']}: {stats['zone_name']} (Avg {stats['avg_level']:.1f})\n")
        else:
            f.write("- No expert zones found\n")
        f.write("\n")
    
    print("Report saved to MOB_LEVELS.md")

if __name__ == '__main__':
    main()
