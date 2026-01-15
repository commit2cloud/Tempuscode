# TempusMUD Visual Zone Maps

This document provides detailed ASCII maps for major zones in the TempusMUD world.

**Legend:**
```
[ # ] = Room (# = room number)
  |   = North-South connection
  —   = East-West connection
  U/D = Up/Down connection
  *   = Special/Important location
  →   = One-way exit
  ↔   = Two-way connection
```

---

## Zone 30: Northern Midgaard Main City ⭐

**The heart of the MUD** - 59 rooms, most connected zone in the world.

### Central Temple Area (3000-3005, 3054, 3063)

```
                    [3054]*
                   Altar
                      |
    [3000]         [3001]*        [3063]
    Reading    ——  Temple    ——  Donation
    Room           Hall           Room
                   | D
                 [3005]*
              Temple Square
              /    |    \
    [3004]—E     [S]    [3006]
    Cleric              Grunting
    Entrance            Boar Inn
       |
    [3003]——[3002]*
    Bar     Sanctum
            (D→7026 Sewer)
```

**Key Locations:**
- **3001 (Temple Hall)**: Central gathering point, 5 exits
- **3005 (Temple Square)**: Outdoor hub with multiple connections
- **3002 (Inner Sanctum)**: Secret passage down to sewers (7026)
- **3054 (Altar)**: Odin statue, north entrance
- **3063 (Donation Room)**: Item donation area

### Market Square Area (3010-3020)

```
    [3010]——[3011]——[3012]——[3013]——[3009]
    Market   Armor   Weapon   Food    Bakery
    Square   Shop    Shop     Shop      |
      |                                 [3014]
    [3015]                              Temple Sq
    Pet                                   ↕
    Shop                               [3005]
```

### City Streets (3020-3040)

The city extends with shops, guilds, and residential areas:
- **Magic Shop** (3025) - Spell components
- **Thieves' Guild** (3027-3030) - Hidden entrance
- **Fighter's Guild** (3035-3040)
- **City Gates** - Connections to other zones

### Major Connections

**From Zone 30:**
- **North (3054)** → Countryside, eventually other zones
- **East (3050s)** → Haon-Dor Light Forest (Zone 60)
- **South (3014)** → Southern Midgaard (Zone 31)
- **West (3035)** → Miden'Nir (Zone 35)
- **Down (3002, 7026)** → Sewers (Zone 70)
- **Special** → Newbie Zone (186), Chessboard (36), God Simplex (12)

---

## Zone 31: Southern part of Midgaard

**48 rooms** - Residential and commercial extension of main city.

```
    [Zone 30]
        ↓
    [3100-3110]
    Main Street South
        |
    [3120-3130]
    Residential District
        |
    [3140-3147]
    South Gate Area
        ↓
    [Zone 35] Miden'Nir
        ↓
    [Zone 79] Redferne's Residence
```

**Major Features:**
- Southern residential areas
- Additional shops and services
- Gateway to Miden'Nir and western zones
- Connection to Redferne's Residence (wizard's home)

---

## Zone 35: Miden'Nir ⭐

**45 rooms** - Major western hub connecting 7 zones!

```
                [Zone 30]
                Northern
                Midgaard
                    ↓
    [Zone 33]   [3500-3510]    [Zone 31]
    Three of ←  Miden'Nir   →  Southern
    Swords      City Center     Midgaard
                    ↓
         ┌──────────┼──────────┐
         ↓          ↓          ↓
    [Zone 40]  [Zone 65]  [Zone 150]
    Mines of   Dwarven    King Welmar's
    Moria      Kingdom    Castle
```

**Strategic Importance:**
- Second most connected zone (7 connections)
- Gateway to western regions
- Access to underground kingdoms
- Route to royal castle

---

## Zone 50: The Great Eastern Desert ⭐

**70 rooms** - Eastern hub connecting 7 zones!

```
                [Zone 30]
                    ↓
                (long path)
                    ↓
         [5000-5020] Desert North
              ↓
         [5021-5040] Desert Central
         /    |    |    \
        ↓     ↓    ↓     ↓
    [Zone   [Zone [Zone [Zone
     51]     52]   53]   54]
    Drow    Thalos Pyramid New
    City                  Thalos
                            ↓
    [5050-5070]        [Zone 120]
    Desert South   →   Rome
```

**Connected Zones:**
- **Zone 51**: Drow City (underground dark elves)
- **Zone 52**: City of Thalos (ancient city)
- **Zone 53**: Great Pyramid (Egyptian dungeon)
- **Zone 54**: New Thalos (largest city - 94 rooms!)
- **Zone 120**: Rome (historical city)
- **Zones 32, 56**: Missing zones (dead end exits)

---

## Zone 60-61: Haon-Dor Forest Region

### Zone 60: Haon-Dor, Light Forest (60 rooms)

```
    [Zone 30] Midgaard
         ↓
    [6000] Forest Entrance
         |
    [6010-6030] Light Forest Path
    (peaceful, safe area)
         |
    [6040-6050] Deeper Woods
         |
    [6060-6099] Dark Transition
         ↓
    [Zone 61] Dark Forest
```

### Zone 61: Haon-Dor, Dark Forest (48 rooms) ⭐

**Forest hub connecting 4 zones:**

```
    [Zone 60] Light Forest
         ↓
    [6100-6110] Dark Forest Edge
         |
    [6120] Forest Center
    /    |    \
   ↓     ↓     ↓
[Zone [Zone  [Zone
  9]    62]    63]
Minos  Orc   Spider
Island Camp  Lair
```

**Connected Adventures:**
- **Zone 9**: River Island of Minos (island dungeon)
- **Zone 62**: The Orc Enclave (orc settlement, 68 rooms)
- **Zone 63**: Arachnos (spider caverns, 52 rooms)

---

## Zone 40: Mines of Moria

**72 rooms** - Large underground mine complex

```
    [Zone 35] Miden'Nir
         ↓
    [4000] Mine Entrance
         |
    [4010-4030] Upper Mines
    /    |    \
   ↓     ↓     ↓
[4040] [4050] [4060]
West   Central East
Tunnels Shaft Passages
   ↓              ↓
[Zone 25]     [Zone 64]
High Tower    Rand's
of Magic      Tower
```

**Connections:**
- **Zone 25**: High Tower of Magic (100-room magical dungeon!)
- **Zone 64**: Rand's Tower (wizard tower, 46 rooms)
- **Zone 35**: Miden'Nir (main entrance)
- **Zones 41, 56**: Missing zones (dead ends)

---

## Zone 70-73: The Sewer System

Multi-level underground dungeon beneath Midgaard.

### Zone 70: The Sewer, First Level (62 rooms)

```
    [Zone 30] (3002 Inner Sanctum)
         ↓ (secret well)
    [7026] Landing
         |
    [7000-7020] Main Sewer
         |
    [7030-7050] Deeper Passages
         |
    [7060-7099] Lower Entrance
         ↓
    [Zone 71] Second Sewer
```

### Zone 71: The Second Sewer (26 rooms)

**Hub for deep sewers:**

```
    [Zone 70] First Level
         ↓
    [7100-7110] Second Level
    /         \
   ↓           ↓
[Zone 72]   [Zone 73]
Sewer       Sewer
Maze        Tunnels
```

### Zone 72: The Sewer Maze (41 rooms)
- Confusing interconnected passages
- Dead ends and loops
- Treasure and monsters

### Zone 73: The Tunnels (46 rooms)
- Linear tunnel system
- Access to underground areas
- Connection back to Zone 71

---

## Zone 25: The High Tower Of Magic

**100 rooms** - Largest zone! Vertical tower dungeon.

```
    [Zone 40] Moria
         ↓
    [2500] Tower Base
         ↑ (stairs/elevator)
    [2510] Level 1
         ↑
    [2520] Level 2
         ↑
    [2530] Level 3
         ↑
     ... (10 levels)
         ↑
    [2590] Level 9
         ↑
    [2599] Tower Peak
```

**Structure:**
- 10 levels, ~10 rooms per level
- Vertical progression (up/down)
- Magical puzzles and challenges
- Connects to Moria (Zone 40)
- References missing Zones 26, -1

---

## Zone 54: New Thalos

**94 rooms** - Second largest zone! Major city.

```
    [Zone 50] Desert
         ↓
    [5400] City Gates
         |
    [5410-5430] Market District
    /    |    \
   ↓     ↓     ↓
[5440] [5460] [5480]
Temple Palace Bazaar
District      Quarter
   |     |     |
   └─────┴─────┘
         ↓
    [5490-5499] City Outskirts
```

**Features:**
- Largest city by room count
- Multiple districts and neighborhoods  
- Connections to desert (Zone 50)
- References missing Zones 55, 56

---

## Zone 186: Newbie Zone

**41 rooms** - Starting area for new players.

```
    [18600] Newbie School
         |
    [18610] Training Grounds
         |
    [18620] Equipment Room
         |
    [18630-18650] Tutorial Path
    (teaches movement, combat, etc.)
         |
    [18660-18680] Practice Area
         |
    [18690] Exit to Midgaard
         ↓
    [Zone 30] Northern Midgaard
```

**Purpose:**
- Tutorial for new players
- Basic equipment
- Safe training area
- Direct path to main city

---

## Zone 53: The Great Pyramid

**60 rooms** - Egyptian-themed dungeon.

```
    [Zone 50] Desert
         ↓
    [5300] Pyramid Entrance
         |
    [5310] Outer Chamber
       / | \
      ↓  ↓  ↓
    [5320-5340] Maze Level
         |
    [5350] Secret Chamber
         |
    [5360] Treasure Room
         |
    [5370-5399] Deep Crypts
```

**Features:**
- Egyptian theme with mummies and traps
- Maze-like structure
- Treasure at lower levels
- Connection to desert (Zone 50)

---

## Zone 150: King Welmar's Castle

**75 rooms** - Royal castle and grounds.

```
    [Zone 35] Miden'Nir
         ↓
    [15000] Castle Approach
         |
    [15010] Castle Gates
         |
    [15020] Courtyard
    /    |    \
   ↓     ↓     ↓
[15030][15040][15050]
West   Throne  East
Wing   Room    Wing
         |
    [15060-15099] Castle Depths
    (dungeons and crypts)
```

**Features:**
- Royal throne room
- Multiple wings and levels
- Castle dungeons
- Guards and nobles

---

## Zone 120: Rome

**67 rooms** - Historical Roman city.

```
    [Zone 50] Desert
    (long journey)
         ↓
    [12000] Rome Gates
         |
    [12010] Forum Romanum
    /    |    \
   ↓     ↓     ↓
[12020][12030][12040]
Temple Senate Colosseum
         |
    [12050-12099] City Districts
```

**Features:**
- Roman architecture and culture
- Famous landmarks (Forum, Colosseum)
- Historical NPCs
- Far eastern location

---

## Zone 65: The Dwarven Kingdom

**51 rooms** - Underground dwarven civilization.

```
    [Zone 35] Miden'Nir
         ↓
    [6500] Mountain Entrance
         |
    [6510] Hall of Kings
         |
    [6520-6540] Living Quarters
    /         \
   ↓           ↓
[6550]      [6560]
Forges      Mines
   |           |
[6570]      [6580]
Throne      Treasury
Room
```

**Features:**
- Underground city
- Dwarven forges and mines
- King's throne room
- Dwarven NPCs and culture

---

## Zone 9: River Island Of Minos

**24 rooms** - Island dungeon accessed from dark forest.

```
    [Zone 61] Dark Forest
         ↓
    [900] Island Shore
         |
    [910] Beach Path
         |
    [920-940] Island Interior
    (maze-like structure)
         |
    [950-960] Central Chamber
         |
    [970-999] Lower Levels
```

**Features:**
- Island theme (Minos mythology)
- Maze-like layout
- Connected to Haon-Dor Dark Forest
- References missing Zone 32

---

## Special Zones

### Zone 0: Limbo - Internal (3 rooms)
```
    [0] Immortal Room
    [1] Void
    [2] Death Room
         ↓
    [Zone 30] Midgaard
```
Administrative zone for immortals and system functions.

---

### Zone 12: God Simplex (7 rooms)
```
    [Zone 30] Midgaard
         ↓
    [1200] Temple Entrance
         |
    [1201-1206] Sacred Halls
    (religious/divine theme)
```
Small religious zone connected to main city.

---

### Zone 36: The Chessboard of Midgaard (67 rooms)
```
    [Zone 30] Midgaard
         ↓
    [3600] Chessboard Edge
         |
    [3610-3660] Chessboard Grid
    (8x8 chessboard layout)
         |
    [3661-3666] Special Squares
```
Puzzle/adventure zone with chess theme.

---

### Zone 33: The Three Of Swords (76 rooms)
```
    [Zone 35] Miden'Nir
         ↓
    [3300] Entrance
         |
    [3310-3375] Dungeon Levels
    (large adventure area)
```
Large dungeon accessible from Miden'Nir.

---

### Zone 64: Rand's Tower (46 rooms)
```
    [Zone 40] Moria
         ↓
    [6400] Tower Base
         ↑
    [6410-6445] Tower Levels
    (vertical wizard tower)
```
Wizard's tower connected to Moria.

---

### Zone 79: Redferne's Residence (20 rooms)
```
    [Zone 31] Southern Midgaard
         ↓
    [7900] Manor Gates
         |
    [7910-7919] Wizard's Home
    (private residence)
```
Small wizard residence off southern Midgaard.

---

## Navigation Tips

### Fast Travel Routes

**Newbie to Eastern Desert:**
Zone 186 → 30 → (long path) → 50
*Estimated: 15-20 rooms*

**Midgaard to Moria:**
Zone 30 → 31 → 35 → 40
*Estimated: 10-15 rooms*

**City to Sewers:**
Zone 30 (room 3002) → D → Zone 70 (room 7026)
*Secret shortcut! Only 1 room*

**Forest to Spider Lair:**
Zone 30 → 60 → 61 → 63
*Estimated: 20-25 rooms*

### Recommended Exploration Order

**Beginner** (Levels 1-10):
1. Zone 186 (Newbie Zone)
2. Zone 30 (Northern Midgaard)
3. Zone 31 (Southern Midgaard)
4. Zone 60 (Haon-Dor Light Forest)
5. Zone 70 (Sewer Level 1)

**Intermediate** (Levels 10-20):
1. Zone 61 (Haon-Dor Dark Forest)
2. Zone 35 (Miden'Nir)
3. Zone 50 (Great Eastern Desert)
4. Zone 52 (City of Thalos)
5. Zone 62 (Orc Enclave)

**Advanced** (Levels 20+):
1. Zone 40 (Mines of Moria)
2. Zone 25 (High Tower of Magic)
3. Zone 53 (Great Pyramid)
4. Zone 54 (New Thalos)
5. Zone 65 (Dwarven Kingdom)
6. Zone 150 (King Welmar's Castle)

---

## Zone 56: Bramblebrook - Halfling Village ✨ NEW!

**A peaceful halfling farming community** - 21 rooms, levels 18-22.

### Full Village Layout

```
                                [Zone 15]
                               The Straight Path
                                     ↓ (1500 south)
                                [5619] (north to 1500)
                            Village Path Entrance
                                     |
    [5614]——[5615]——[5616]——————[5600]——————[5617]——[5618]
   Fletcher Finnegan's The Cozy  Village    Training   Bramble's
            Tailor    Burrow Inn  Entrance     Yard     Home
                                     |
                                  [5601]*
                              Village Square
                                  /  |  \
                         [5602] [5603] [5604]
                         Rosie's Cozy  General
                         Rest    Burrow Store
                         Tavern  (Inn)  (Milo)
                           |
                        [5605]
                      Inn Kitchen
                           |
                        [5606]
                      Pip's Bakery
                           |
                        [5609]
                      Daisy's Farm
                      /    |    \
              [5610] [5611] [5612] [5613]
              Barn   Chicken Rabbit Small
                     Coop    Hutch  Cottage
                                      |
                                   [5620]
                                  Cozy Home
```

### Room Descriptions

**Main Entrance & Square:**
- **5600:** Village Path Entrance - Connects to Zone 15, welcoming gateway
- **5601:** Village Square - Central hub with fountain, connects to all major areas
- **5619:** Village Path (north exit back to Zone 15, room 1500)

**Tavern & Inn (West Wing):**
- **5602:** Rosie's Rest Tavern - Warm, cozy tavern with fireplace (Rosie, innkeeper lvl 19)
- **5603:** The Cozy Burrow Inn - Resting area with comfortable beds
- **5605:** Inn Kitchen - Food preparation area (Cook, lvl 19)
- **5606:** Pip's Bakery - Famous halfling bread (Pip, baker lvl 18)

**Shops (Center-East):**
- **5604:** General Store - Basic supplies (Milo, merchant lvl 19)
- **5614:** Fletcher's Shop - Bows and slings (Fletcher, lvl 18)
- **5615:** Finnegan's Tailor - Clothing and light armor (Finnegan, lvl 18)

**Inn & Training (East Wing):**
- **5616:** The Cozy Burrow Inn (duplicate entrance)
- **5617:** Training Yard - Combat practice area (Bramble, trainer lvl 21)
- **5618:** Bramble's Cottage - Trainer's home

**Farming District (South):**
- **5609:** Daisy's Farm - Main farmhouse (Daisy, farmer lvl 17)
- **5610:** Barn - Storage and animal shelter
- **5611:** Chicken Coop - Chickens (lvl 15)
- **5612:** Rabbit Hutch - Rabbits (lvl 16)
- **5613:** Small Cottage - Farmer's home
- **5620:** Cozy Halfling Home - Residential area

### Major Connections

**To/From Zone 15:**
- **5619 (north)** → **1500 (Zone 15, south exit)**
- Creates two-way connection between The Straight Path and Bramblebrook

### Key NPCs & Levels

- **Bramble** (Trainer, lvl 21) - Teaches combat skills at Training Yard
- **Rosie** (Innkeeper, lvl 19) - Runs tavern, warm and motherly
- **Cook** (lvl 19) - Prepares meals in kitchen
- **Milo** (Merchant, lvl 19) - Sells general goods
- **Pip** (Baker, lvl 18) - Famous for halfling bread
- **Finnegan** (Tailor, lvl 18) - Makes clothes and armor
- **Fletcher** (lvl 18) - Crafts bows and slings
- **Daisy** (Farmer, lvl 17) - Tends the farm
- **Villagers** (lvl 18) - Friendly halfling residents (multiple)
- **Guards** (lvl 20) - Village protection (multiple)
- **Chickens** (lvl 15) - Farm animals
- **Rabbits** (lvl 16) - Farm animals

### Notable Items

**Food & Consumables:**
- Halfling bread (+4 hunger, famous local specialty)
- Pipeweed (halfling favorite)
- Village ale (refreshing)
- Hearty stew (+3 hunger)

**Weapons:**
- Halfling sling (1d4+1, +1 hitroll)
- Short sword (1d6+1)
- Dagger (1d4)
- Quarterstaff (1d6)

**Armor:**
- Leather vest (2 AC)
- Leather boots (1 AC)
- Leather bracers (1 AC)

**Quest Items:**
- Training certificate (proof of completion)
- Carved wooden pipe (decorative)
- Festival ribbon (colorful)

### Tips for Visitors

1. **Level Range:** Best for levels 18-22
2. **Peaceful Zone:** Good for rest and resupply
3. **Training Available:** Bramble offers combat skill training
4. **Connection Point:** Accessible only from Zone 15 (The Straight Path)
5. **Atmosphere:** Friendly, pastoral, relaxing - a nice break from dangerous dungeons

---

## Summary Statistics

**Total World:**
- 31 active zones ✅
- 1,878 rooms
- 3 major hubs (Zones 30, 35, 50)
- 4 sewer levels (Zones 70-73)
- 2 mega-zones with 90+ rooms (Zones 25, 54)
- ✨ 1 new halfling village (Zone 56)

**Connectivity:**
- Most connected: Zone 30 (11 connections)
- Hub zones: 30, 35, 50, 61, 40
- Longest chain: ~6-8 zones from edge to edge
- ✅ Zone 15 now connected via Zone 56!

**Exploration Time Estimates:**
- Single zone: 30 minutes - 2 hours
- Major hub: 1-3 hours
- Full world: 50-100+ hours

Happy exploring! 🗺️
