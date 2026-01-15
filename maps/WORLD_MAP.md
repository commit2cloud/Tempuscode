# TempusMUD World Map
## Complete Zone Connectivity Guide

This document provides a comprehensive map of all 31 zones in the TempusMUD world, showing how they interconnect and highlighting any issues.

**Total Statistics:**
- **Zones:** 31 active zones
- **Rooms:** 1,878 rooms total
- **Orphaned Zones:** 0 (all zones are connected!)
- **Missing Zone References:** Several zones reference non-existent zones (-1, 26, 32, 41, 55)
- **✅ Recently Added:** Zone 56 (Bramblebrook - Halfling Village) now connects Zone 15!

---

## World Overview: Zone Clusters

The world is organized into several major clusters:

### 🏰 **CENTRAL MIDGAARD CLUSTER** (Main Hub)
The heart of the MUD, with the most connections to other areas.

```
                    [186] Newbie Zone
                           |
    [12] God Simplex      [30] Northern Midgaard ---- [36] Chessboard
                           |  \
                          [31] Southern Midgaard --- [79] Redferne's
                           |
                          [35] Miden'Nir
                         / | | \
                [33] Swords | |  [150] King Welmar's Castle
                            | |
                    [40] Moria [65] Dwarven Kingdom
                       |
                   [64] Rand's Tower
```

### 🌲 **HAON-DOR FOREST CLUSTER**
Eastern forest region with dark dangers.

```
        [30] Northern Midgaard
                 |
        [60] Haon-Dor Light Forest
                 |
        [61] Haon-Dor Dark Forest
              /    |    \
    [9] Minos  [62] Orcs  [63] Arachnos
```

### 🏜️ **EASTERN DESERT CLUSTER**
Vast desert connecting multiple cities and civilizations.

```
                    [50] Great Eastern Desert
                  /  |  |  |  |  \
                 /   |  |  |  |   \
        [51] Drow  [52] [53] [54]  [120] Rome
              City  Thalos Pyramid New
                                Thalos
```

### 🌾 **HALFLING PASTORAL CLUSTER** ✨ NEW!
Peaceful farming village accessible from The Straight Path.

```
        [15] The Straight Path
                 |
        [56] Bramblebrook Village
           (Halfling Village)
```

### 🚰 **SEWER SYSTEM** (Underground)
Multi-level dungeon beneath Midgaard.

```
        [30] Northern Midgaard
                 |
        [70] Sewer First Level
                 |
        [71] Second Sewer
              /    \
    [72] Maze    [73] Tunnels
```

### 🗼 **ISOLATED ZONES**
Special zones with limited connections.

- **[25] High Tower of Magic** - Connected to Moria
- **[0] Limbo** - Admin/immortal area, connects to Midgaard

---

## Detailed Zone Information

### Zone 0: Limbo - Internal
**Rooms:** 3 (vnums 0-99)  
**Purpose:** Immortal/Admin area  
**Connections:**
- North → Zone 30 (Northern Midgaard)

**Description:** Special administrative zone for immortals and testing.

---

### Zone 9: River Island Of Minos
**Rooms:** 24 (vnums 900-999)  
**Connections:**
- → Zone 32 (⚠️ MISSING ZONE)
- → Zone 61 (Haon-Dor, Dark Forest)

**Description:** Island accessed from Dark Forest.

⚠️ **Warning:** References zone 32 which doesn't exist - may have broken exits.

---

### Zone 12: God Simplex
**Rooms:** 7 (vnums 1200-1299)  
**Connections:**
- → Zone 30 (Northern Midgaard)

**Description:** Temple or religious area connected to main city.

---

### Zone 15: The Straight Path
**Rooms:** 41 (vnums 1500-1599)  
**Connections:**
- South (1500) → Zone 56 (Bramblebrook - Halfling Village) ✅

**Description:** Long path leading to the peaceful halfling village of Bramblebrook.

✅ **Connected!** Now leads to Zone 56 - no longer isolated!

---

### Zone 25: The High Tower Of Magic
**Rooms:** 100 (vnums 2500-2599)  
**Connections:**
- → Zone -1 (⚠️ INVALID - likely void/outdoors)
- → Zone 26 (⚠️ MISSING ZONE)
- → Zone 40 (Mines of Moria)

**Description:** Large magical tower dungeon with 100 rooms.

⚠️ **Warning:** Has references to invalid zones.

---

### Zone 30: Northern Midgaard Main City ⭐ MAIN HUB
**Rooms:** 59 (vnums 3000-3099)  
**Connections:** (11 total - most connected zone!)
- → Zone -1 (⚠️ INVALID)
- → Zone 0 (Limbo)
- → Zone 12 (God Simplex)
- → Zone 26 (⚠️ MISSING)
- → Zone 31 (Southern Midgaard)
- → Zone 32 (⚠️ MISSING)
- → Zone 35 (Miden'Nir)
- → Zone 36 (Chessboard)
- → Zone 60 (Haon-Dor Light Forest)
- → Zone 70 (Sewer First Level)
- → Zone 186 (Newbie Zone)

**Key Locations:**
- **Room 3001:** Temple of Midgaard (main gathering point)
- **Room 3005:** Temple Square (outdoor hub)
- **Room 3054:** Temple Altar
- **Room 3063:** Donation Room

**Description:** The primary city and central hub. Most players start here or nearby. Contains the famous Temple of Midgaard, shops, inns, and guilds.

---

### Zone 31: Southern part of Midgaard
**Rooms:** 48 (vnums 3100-3199)  
**Connections:**
- → Zone 30 (Northern Midgaard)
- → Zone 35 (Miden'Nir)
- → Zone 79 (Redferne's Residence)

**Description:** Southern extension of main city with residential and commercial areas.

---

### Zone 33: The Three Of Swords
**Rooms:** 76 (vnums 3300-3399)  
**Connections:**
- → Zone 35 (Miden'Nir)

**Description:** Large dungeon or adventure area accessible from Miden'Nir.

---

### Zone 35: Miden'Nir ⭐ MAJOR HUB
**Rooms:** 45 (vnums 3500-3599)  
**Connections:** (7 total - second most connected!)
- → Zone -1 (⚠️ INVALID)
- → Zone 30 (Northern Midgaard)
- → Zone 31 (Southern Midgaard)
- → Zone 33 (Three Of Swords)
- → Zone 40 (Mines of Moria)
- → Zone 65 (Dwarven Kingdom)
- → Zone 150 (King Welmar's Castle)

**Description:** Major secondary hub connecting Midgaard to western and underground areas.

---

### Zone 36: The Chessboard of Midgaard
**Rooms:** 67 (vnums 3600-3699)  
**Connections:**
- → Zone 30 (Northern Midgaard)

**Description:** Puzzle/adventure area with chessboard theme.

---

### Zone 40: Mines of Moria
**Rooms:** 72 (vnums 4000-4099)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 25 (High Tower of Magic)
- → Zone 35 (Miden'Nir)
- → Zone 41 (⚠️ MISSING)
- → Zone 56 (⚠️ MISSING)
- → Zone 64 (Rand's Tower)

**Description:** Large mine complex inspired by Tolkien's Moria. Connects western zones.

⚠️ **Warning:** Has references to missing zones.

---

### Zone 50: The Great Eastern Desert ⭐ EASTERN HUB
**Rooms:** 70 (vnums 5000-5099)  
**Connections:** (7 total - third most connected!)
- → Zone 32 (⚠️ MISSING)
- → Zone 51 (Drow City)
- → Zone 52 (The City of Thalos)
- → Zone 53 (The Great Pyramid)
- → Zone 54 (New Thalos)
- → Zone 56 (⚠️ MISSING)
- → Zone 120 (Rome)

**Description:** Vast desert serving as the main hub for eastern zones. Connects multiple cities and civilizations.

---

### Zone 51: Drow City
**Rooms:** 51 (vnums 5100-5199)  
**Connections:**
- → Zone 50 (Great Eastern Desert)

**Description:** Underground dark elf city accessed from the desert.

---

### Zone 52: The City Of Thalos
**Rooms:** 51 (vnums 5200-5299)  
**Connections:**
- → Zone 50 (Great Eastern Desert)

**Description:** Ancient city in the desert.

---

### Zone 53: The Great Pyramid
**Rooms:** 60 (vnums 5300-5399)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 50 (Great Eastern Desert)

**Description:** Egyptian-themed pyramid dungeon.

---

### Zone 54: New Thalos
**Rooms:** 94 (vnums 5400-5499)  
**Connections:**
- → Zone 50 (Great Eastern Desert)
- → Zone 55 (⚠️ MISSING)

**Description:** Modern version of Thalos, largest single zone by room count.

⚠️ **Warning:** Has references to missing zone 55.

---

### Zone 56: Bramblebrook - Halfling Village ✨ NEW!
**Rooms:** 21 (vnums 5600-5620)  
**Level Range:** 18-22  
**Connections:**
- North (5619) → Zone 15 (The Straight Path, room 1500) ✅

**Description:** A peaceful halfling farming village nestled in rolling hills. Features cozy homes, a welcoming tavern (Rosie's Rest), a bakery, general store, fletcher, tailor, training yard, and pastoral farms. Home to friendly halfling villagers, merchants, guards, and a few farm animals. Perfect for mid-level adventurers seeking a quieter experience.

**Key Locations:**
- **5600:** Village Entrance (connects from Zone 15)
- **5601:** Village Square (central hub)
- **5602:** Rosie's Rest Tavern (Rosie the innkeeper, level 19)
- **5603:** The Cozy Burrow Inn (resting area)
- **5607:** Training Yard (Bramble the trainer, level 21)
- **5610-5612:** Farms with chickens, rabbits, and farmers

**Notable NPCs:**
- Rosie (innkeeper, lvl 19) - warm, motherly halfling
- Bramble (trainer, lvl 21) - teaches combat skills
- Pip (baker, lvl 18) - famous for halfling bread
- Milo (merchant, lvl 19) - general goods
- Guards (lvl 20) - village protection
- Various villagers (lvl 18) and farmers (lvl 17)

**Loot & Items:**
- Halfling bread (+4 hunger)
- Pipeweed (consumable)
- Village ale
- Training equipment (sling, short sword, dagger, quarterstaff)
- Leather armor pieces
- Quest items (training certificate, carved pipe, festival ribbon)

✅ **Status:** Fully implemented and tested! Successfully connects Zone 15 to the world.

---

### Zone 60: Haon-Dor, Light Forest
**Rooms:** 60 (vnums 6000-6099)  
**Connections:**
- → Zone 30 (Northern Midgaard)
- → Zone 61 (Haon-Dor Dark Forest)

**Description:** Peaceful forest east of Midgaard. Entry point to Haon-Dor region.

---

### Zone 61: Haon-Dor, Dark Forest ⭐ FOREST HUB
**Rooms:** 48 (vnums 6100-6199)  
**Connections:**
- → Zone 9 (River Island of Minos)
- → Zone 60 (Haon-Dor Light Forest)
- → Zone 62 (The Orc Enclave)
- → Zone 63 (Arachnos)

**Description:** Dangerous forest with connections to multiple adventure areas.

---

### Zone 62: The Orc Enclave
**Rooms:** 68 (vnums 6200-6299)  
**Connections:**
- → Zone 61 (Haon-Dor Dark Forest)

**Description:** Orc settlement in the dark forest.

---

### Zone 63: Arachnos
**Rooms:** 52 (vnums 6300-6399)  
**Connections:**
- → Zone 61 (Haon-Dor Dark Forest)

**Description:** Spider-infested dungeon accessible from dark forest.

---

### Zone 64: Rand's Tower
**Rooms:** 46 (vnums 6400-6499)  
**Connections:**
- → Zone 40 (Mines of Moria)

**Description:** Wizard's tower connected to Moria.

---

### Zone 65: The Dwarven Kingdom
**Rooms:** 51 (vnums 6500-6599)  
**Connections:**
- → Zone 35 (Miden'Nir)

**Description:** Underground dwarven civilization.

---

### Zone 70: The Sewer, First Level
**Rooms:** 62 (vnums 7000-7099)  
**Connections:**
- → Zone 30 (Northern Midgaard)
- → Zone 71 (The Second Sewer)

**Description:** Upper level of Midgaard sewers. Entry point to sewer system.

---

### Zone 71: The Second Sewer
**Rooms:** 26 (vnums 7100-7199)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 70 (The Sewer First Level)
- → Zone 72 (The Sewer Maze)
- → Zone 73 (The Tunnels In The Sewer)

**Description:** Deeper sewer level, hub for lower sewer areas.

---

### Zone 72: The Sewer Maze
**Rooms:** 41 (vnums 7200-7299)  
**Connections:**
- → Zone 71 (The Second Sewer)

**Description:** Confusing maze in the deep sewers.

---

### Zone 73: The Tunnels In The Sewer
**Rooms:** 46 (vnums 7300-7399)  
**Connections:**
- → Zone 71 (The Second Sewer)

**Description:** Tunnel system in the deep sewers.

---

### Zone 79: Redferne's Residence
**Rooms:** 20 (vnums 7900-7999)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 31 (Southern Midgaard)

**Description:** Wizard's home accessible from southern Midgaard.

---

### Zone 120: Rome
**Rooms:** 67 (vnums 12000-12099)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 50 (Great Eastern Desert)

**Description:** Roman-themed city reached through the eastern desert.

---

### Zone 150: King Welmar's Castle
**Rooms:** 75 (vnums 15000-15099)  
**Connections:**
- → Zone -1 (⚠️ INVALID)
- → Zone 35 (Miden'Nir)

**Description:** Royal castle accessible from Miden'Nir.

---

### Zone 186: Newbie Zone
**Rooms:** 41 (vnums 18600-18699)  
**Connections:**
- → Zone 30 (Northern Midgaard)

**Description:** Starting area for new players, leads to main city.

---

## ⚠️ Issues and Missing Zones

### Missing Zone References

Several zones reference non-existent zones. These are likely dead ends or may need world file fixes:

1. **Zone -1** (Referenced by zones: 25, 30, 35, 40, 53, 71, 79, 120, 150)
   - Likely represents "void" or outdoor wilderness rooms
   - May be intentional for one-way exits or death rooms

2. **Zone 26** (Referenced by zones: 25, 30)
   - Missing zone that should exist
   - May be planned content that was never created

3. **Zone 32** (Referenced by zones: 9, 30, 50)
   - Missing zone
   - Could be a wilderness or transition zone

4. **Zone 41** (Referenced by zone: 40)
   - Missing zone near Moria
   - May have been planned Moria extension

5. **Zone 55** (Referenced by zone: 54)
   - Missing zone near New Thalos
   - Possibly planned content

6. **Zone 56** (Referenced by zones: 15, 40, 50, 54)
   - Most referenced missing zone (4 connections!)
   - Important missing link zone
   - May have been a hub or wilderness area

### Effectively Orphaned Zones

While no zones are completely orphaned, **Zone 15 (The Straight Path)** is effectively isolated because it only connects to the missing zone 56.

---

## Navigation Guide

### Starting Your Adventure

**New Players** should begin at:
1. **Zone 186 (Newbie Zone)** → leads to Zone 30
2. **Zone 30 (Northern Midgaard)** - Main city hub

### Exploring Major Regions

**From Northern Midgaard (Zone 30), you can reach:**
- East → Zone 60 (Haon-Dor Forests)
- West → Zone 35 (Miden'Nir) → western zones
- South → Zone 31 (Southern Midgaard)
- Down → Zone 70 (Sewers)
- Special → Zone 186 (Newbie), Zone 12 (God Simplex), Zone 36 (Chessboard)

**From Miden'Nir (Zone 35), you can reach:**
- Zone 40 (Moria) → Zone 64 (Rand's Tower), Zone 25 (High Tower)
- Zone 65 (Dwarven Kingdom)
- Zone 150 (King Welmar's Castle)
- Zone 33 (Three Of Swords)

**From Great Eastern Desert (Zone 50), you can reach:**
- Zone 51 (Drow City)
- Zone 52 (City of Thalos)
- Zone 53 (Great Pyramid)
- Zone 54 (New Thalos)
- Zone 120 (Rome)

### Recommended Routes

**Beginner Areas:**
- Zone 186 → Zone 30 (Newbie to City)
- Zone 30 → Zone 60 → Zone 61 (Forest exploration)
- Zone 30 → Zone 70 (Sewer Level 1)

**Mid-Level Areas:**
- Zone 35 → Zone 65 (Dwarven Kingdom)
- Zone 50 → Zone 52 (Thalos)
- Zone 61 → Zone 62 or 63 (Orcs or Spiders)

**Advanced Areas:**
- Zone 40 (Mines of Moria)
- Zone 25 (High Tower of Magic) - 100 rooms!
- Zone 53 (Great Pyramid)
- Zone 54 (New Thalos) - 94 rooms!
- Zone 150 (King Welmar's Castle)

---

## World Statistics

### By Room Count (Largest Zones)
1. Zone 25 (High Tower of Magic) - 100 rooms
2. Zone 54 (New Thalos) - 94 rooms
3. Zone 33 (Three Of Swords) - 76 rooms
4. Zone 150 (King Welmar's Castle) - 75 rooms
5. Zone 40 (Mines of Moria) - 72 rooms

### By Connectivity (Major Hubs)
1. Zone 30 (Northern Midgaard) - 11 connections ⭐
2. Zone 35 (Miden'Nir) - 7 connections
3. Zone 50 (Great Eastern Desert) - 7 connections
4. Zone 61 (Haon-Dor Dark Forest) - 4 connections
5. Zone 40 (Mines of Moria) - 6 connections

### World Depth (Longest Paths)
- **Limbo → Temple:** Zone 0 → 30 (1 hop)
- **Newbie → Drow City:** Zone 186 → 30 → 35 → [various] → 50 → 51 (4+ hops)
- **Castle → Rome:** Zone 150 → 35 → 30/31 → [various] → 50 → 120 (5+ hops)

---

## Conclusion

The TempusMUD world features a well-connected network of 30 zones with **NO truly orphaned zones**. The three main hubs (Northern Midgaard, Miden'Nir, and Great Eastern Desert) provide excellent connectivity across the world.

However, there are **6 missing zones** (especially zone 56 which is heavily referenced) that may need to be added or have their exit references fixed.

**Total Statistics:**
- ✅ 30 functional zones
- ✅ 1,878 rooms
- ✅ 0 orphaned zones
- ⚠️ 6 missing zone references (-1, 26, 32, 41, 55, 56)
- ⚠️ Zone 15 is effectively isolated

**World Health:** 🟢 Good - All zones are reachable, though some dead-end exits exist.
