# TempusMUD Maps Directory
## World Navigation & Zone Documentation

This directory contains comprehensive maps and documentation for all zones in the TempusMUD world.

---

## 📚 Available Maps

### 🌍 World Overview
- **[WORLD_MAP.md](WORLD_MAP.md)** - Complete zone connectivity guide
  - 31 active zones
  - Connection diagrams
  - Zone clusters and regions
  - Detailed zone information
  - Missing zone references

- **[CONNECTIVITY_GRAPH.md](CONNECTIVITY_GRAPH.md)** - Visual connectivity graph
  - ASCII world map
  - Connection matrix
  - Hub zone analysis
  - Distance calculations
  - Exploration paths

- **[ORPHANED_ZONES_REPORT.md](ORPHANED_ZONES_REPORT.md)** - Zone connectivity status
  - ✅ Zone 56 resolution documented
  - Remaining missing zones
  - Impact analysis
  - Fix recommendations

### 🗺️ Detailed Zone Maps
- **[ZONE_MAPS.md](ZONE_MAPS.md)** - ASCII maps of major zones
  - Visual room layouts
  - Connection points
  - NPC locations
  - Item locations
  - Navigation guides

### 🏛️ Special Area Maps
- **[TEMPLE_MAP.md](TEMPLE_MAP.md)** - Temple of Midgaard (Zone 30)
  - Detailed room-by-room guide
  - Hidden passages
  - Secret areas
  
- **[ZONE_56_MAP.md](ZONE_56_MAP.md)** - Bramblebrook Halfling Village ✨ NEW!
  - Complete village layout
  - NPC directory
  - Item guide
  - Quest ideas
  - Navigation tips

- **[ZONE_56_BRAMBLEBROOK.md](ZONE_56_BRAMBLEBROOK.md)** - Zone 56 design document
  - Original concept and lore
  - Design philosophy
  - Implementation notes
  - Background story

---

## 🎯 Quick Zone Reference

### Major Hubs
- **Zone 30:** Northern Midgaard (main city) - 59 rooms, 11 connections ⭐
- **Zone 35:** Miden'Nir - Central hub with multiple zone access
- **Zone 50:** Great Eastern Desert - Eastern hub connecting 6+ zones

### Popular Zones by Level

**Newbie (1-10):**
- Zone 186: Newbie Zone
- Zone 30: Northern Midgaard (safe areas)

**Low Level (10-20):**
- Zone 31: Southern Midgaard
- Zone 60: Haon-Dor Light Forest
- Zone 56: Bramblebrook Village (18-22) ✨

**Mid Level (20-35):**
- Zone 61: Haon-Dor Dark Forest
- Zone 52: City of Thalos
- Zone 54: New Thalos

**High Level (35-50):**
- Zone 40: Mines of Moria
- Zone 25: High Tower of Magic
- Zone 65: Dwarven Kingdom

**Epic (50+):**
- Zone 9: River Island of Minos
- Zone 62: Orc Territory
- Zone 63: Arachnos

---

## 🌐 World Statistics

**Total Zones:** 31 active zones  
**Total Rooms:** 1,878 rooms  
**Connectivity:** All zones connected (0 orphaned zones)  
**Largest Zone:** Zone 54 (New Thalos) - 94 rooms  
**Most Connected:** Zone 30 (Northern Midgaard) - 11 connections  

### Zone Clusters
- 🏰 Central Midgaard Cluster (Zones 30, 31, 35)
- 🌲 Haon-Dor Forest Cluster (Zones 60, 61, 9, 62, 63)
- 🏜️ Eastern Desert Cluster (Zones 50, 51, 52, 53, 54, 120)
- 🌾 Halfling Pastoral Cluster (Zone 56) ✨
- 🚰 Sewer System (Zones 70, 71, 72, 73)
- 🗼 Special/Isolated Zones (0, 12, 15, 25)

---

## 🧭 Navigation Tips

### Finding Your Way
1. Check WORLD_MAP.md for zone connections
2. Use ZONE_MAPS.md for detailed room layouts
3. Major hubs (Zones 30, 35, 50) connect to most areas
4. Sewers (Zone 70+) form underground network

### Common Routes

**To Eastern Desert:**
```
Zone 30 (Midgaard) → Zone 35 (Miden'Nir) → Zone 50 (Desert)
```

**To Haon-Dor:**
```
Zone 30 (Midgaard) → Zone 60 (Light Forest) → Zone 61 (Dark Forest)
```

**To Bramblebrook Village:** ✨
```
Zone 30 (Midgaard) → ... → Zone 15 (Straight Path) → Zone 56 (Bramblebrook)
```

**To Moria:**
```
Zone 30 (Midgaard) → Zone 35 (Miden'Nir) → Zone 40 (Moria)
```

---

## 📊 Map Legend

### Symbols Used in Maps
```
[ # ]   = Room (# = room number/vnum)
  |     = North-South connection
  —     = East-West connection
  /  \  = Diagonal connections
  U/D   = Up/Down connection
  *     = Special/Important location
  →     = One-way exit
  ↔     = Two-way connection
  ⭐    = Major hub
  ⚠️    = Warning/Danger
  ✅    = Verified/Working
  ✨    = New content
```

### Zone Status Indicators
- ✅ **Connected** - Zone is accessible and functional
- ⚠️ **Warning** - Has issues (missing exits, broken connections)
- 🔒 **Restricted** - Limited access (immortal only, quest required)
- ✨ **New** - Recently added content

---

## 🛠️ For Builders & Immortals

### Zone Files Location
```
sample_lib/world/
├── wld/    (room definitions)
├── mob/    (mobile definitions)
├── obj/    (object definitions)
└── zon/    (zone configurations)
```

### Creating New Zones
1. Choose available VNUM range (check WORLD_MAP.md)
2. Create .wld, .mob, .obj, .zon files
3. Update index files
4. Add connections to existing zones
5. Test thoroughly
6. Document in maps/ directory

### Recent Additions
- **Zone 56:** Bramblebrook - Halfling Village (January 15, 2026)
  - 21 rooms (5600-5620)
  - Connects Zone 15 to world
  - Peaceful farming theme
  - Levels 18-22

---

## 📝 Contributing

### Adding Zone Documentation
1. Create detailed map in ZONE_MAPS.md
2. Update WORLD_MAP.md with connections
3. Add individual ZONE_XX_MAP.md if complex
4. Update this README with zone info

### Map Format Guidelines
- Use ASCII art for clarity
- Include room vnums
- Mark important NPCs
- Note special items/features
- Indicate danger levels
- Document connections clearly

---

## 📖 Additional Resources

- **QUICK_REFERENCE.txt** - Basic MUD commands and mechanics
- **ZONE_56_BRAMBLEBROOK.md** - Halfling village lore and design
- **README.md** - Main project documentation
- **CHANGELOG.md** - Server and content updates

---

## 🗺️ Exploration Time Estimates

| Zone Type | Exploration Time |
|-----------|------------------|
| Small zone (10-20 rooms) | 30 min - 1 hour |
| Medium zone (20-50 rooms) | 1-2 hours |
| Large zone (50-100 rooms) | 2-4 hours |
| Major hub | 1-3 hours |
| Full world exploration | 50-100+ hours |

---

**Happy Exploring!** 🎮⚔️🗺️

*Last Updated: January 15, 2026*  
*Zones Documented: 31*  
*Total Rooms: 1,878*
