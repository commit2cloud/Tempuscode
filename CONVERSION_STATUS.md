# CircleMUD to TempusMUD Conversion Status

**Date:** January 9, 2026  
**Status:** In Progress - Paused for Weekend

## What We've Accomplished

### 1. ✅ Successfully Built TempusMUD on macOS
- Fixed 6+ macOS compatibility issues in source code
- Compiled successfully with all dependencies
- Server binary: `bin/circle` (3.2MB)

### 2. ✅ Set Up PostgreSQL Database
- Created user: `realm`
- Created database: `devtempus`
- Loaded schema from `sample_lib/etc/tempus.sql`

### 3. ✅ Created Level 99 Immortal Character
- Account: `drcawthon[1]`
- Character: `Fang[1]` (Level 99 god)
- Character file: `sample_lib/players/character/1/1.dat`

### 4. ✅ Downloaded CircleMUD 3.1 World Content
- **30 zones** with:
  - **1,880 rooms**
  - **569 mobiles**
  - **679 objects**
- Source: https://www.circlemud.org/pub/CircleMUD/3.x/circle-3.1.tar.gz
- Backed up to: `/tmp/circle-3.1/`

### 5. ✅ Created Conversion Script
- Script: `convert_zones.py`
- Converts CircleMUD zone format to TempusMUD format
- Successfully converted:
  - Zone headers (added TIME_FRAME, PLANE, flags, etc.)
  - Zone commands (added PROB field)
- Backup of original files: `sample_lib/world/zon/backup_circlemud/`

## Current Issue: Zone Range Conflicts

### The Problem
TempusMUD uses a range-based zone system where:
```
zone[X-1].top < room_number <= zone[X].top
```

CircleMUD room files explicitly assign each room to a zone number (in the room's data), but the zone top numbers don't align correctly.

**Example:**
- Zone 0 header says `top=99` (should cover rooms 0-99)
- Zone 1 header says `top=99` (would cover nothing since 99 < room <= 99 is empty)
- Room #3 in `0.wld` claims to belong to zone #1
- But mathematically: `99 < 3 <= 99` is FALSE
- Result: Server error "Room 3 outside of any zone"

### Rooms vs Zones Mismatch
```
Defined Zones: 0, 1, 2, 4, 9, 10, 12, 15, 25, 30, 31, 33, 34, 35, 36, 40, 50-54, 60-65, 70-73, 79, 120, 150, 186

Zones Referenced in Rooms: 0, 1, 2, 4, 9, 10, 12, 15, 25, 30, 31, 33, 34, 35, 36, 40, 50-53, ...

Missing/Stub Zones Created: 1, 2, 4, 10, 34
```

## Next Steps (For Monday)

### Option 1: Fix Zone Top Numbers (Recommended)
Modify zone headers to have non-overlapping ranges:
- Zone 0: top = 1 (covers rooms 0-1)
- Zone 1: top = 99 (covers rooms 2-99)  
- Zone 2: top = 899 (covers rooms 100-899)
- Zone 4: top = 4099 (covers rooms 900-4099)
- Zone 9: top = 999 (covers rooms after previous)
- etc.

### Option 2: Modify Room Zone Assignments
Change the zone number in each room's WLD file to match the actual zone ranges.

### Option 3: Hybrid Approach
- Keep major zones (30, 40, 50, etc.) as-is since they likely work
- Only fix the low-numbered conflicting zones (0, 1, 2, 4, 10)

## Files to Review Monday

1. **Conversion Script:** `convert_zones.py`
2. **Zone Files:** `sample_lib/world/zon/*.zon`
3. **Room Files:** `sample_lib/world/wld/*.wld`
4. **Backup:** `sample_lib/world/zon/backup_circlemud/`

## Commands to Resume

```bash
# Navigate to project
cd /Users/commit2cloud/github/tempusmud/Tempuscode

# Test server start
CIRCLE_DATADIR=sample_lib ./bin/circle

# Check which room is failing
# Look for "Room X outside of any zone" error

# View zone ranges
grep "^[0-9]" sample_lib/world/zon/*.zon | head -20

# View room zone assignments  
cd sample_lib/world/wld
for f in *.wld; do 
  echo "=== $f ===" 
  grep "^[0-9] " $f | head -3
done
```

## Resources

- **CircleMUD Areas:** https://www.circlemud.org/pub/CircleMUD/contrib/areas/
- **TempusMUD Docs:** `doc/OLD-DOCS/format.doc`
- **OLC Guide:** `sample_lib/text/olc_creation_guide`
- **Zone Format:** `doc/OLD-DOCS/format.doc` lines 183-250

## Questions for Monday

1. Should we preserve CircleMUD's zone numbering or renumber everything sequentially?
2. Are there existing TempusMUD zones we should preserve from git history?
3. Do we want to keep all 30 CircleMUD zones or start with a subset?

---

**Server Port:** 4040  
**Database:** PostgreSQL on localhost  
**God Character:** Fang (level 99)
