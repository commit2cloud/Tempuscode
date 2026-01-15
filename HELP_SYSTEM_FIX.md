# TempusMUD Help System Fix

## Problem

The help command was not working because the help system database was empty. The help index file (`sample_lib/text/help_data/index`) only contained "0", meaning no help topics were loaded.

## Root Cause

TempusMUD uses a custom help system that stores:
1. An index file listing all help topics
2. Individual `.topic` files containing the help text

The CircleMUD world files we imported did not include help data, so the help system had no topics to display.

## Solution Applied

### 1. Created Help Index

Updated `sample_lib/text/help_data/index` with 10 basic help topics:

**Format:**
```
<top_id>
<idnum> <groups> <counter> <flags> <owner>
<name>
<keywords>
```

**Fields explained:**
- `top_id`: Highest help topic ID number
- `idnum`: Unique ID for this topic
- `groups`: Bitmask of which groups can see this (130 = MISC + PLAYER)
- `counter`: How many times viewed
- `flags`: Topic flags (0 = approved, visible)
- `owner`: Player ID of creator (0 = system)
- `name`: Display name of the topic
- `keywords`: Space-separated search keywords

### 2. Created Help Topic Files

Created individual `.topic` files in `sample_lib/text/help_data/`:
- `0001.topic` - Races help
- `0002.topic` - Commands help
- `0003.topic` - Movement help
- `0004.topic` - Combat help (placeholder)
- `0005.topic` - Communication help (placeholder)
- `0006.topic` - Equipment help (placeholder)
- `0007.topic` - Help help (placeholder)
- `0008.topic` - Skills help (placeholder)
- `0009.topic` - Spells help (placeholder)
- `0010.topic` - Classes help (placeholder)

**Topic File Format:**
```
<idnum>

<help text content>
```

### 3. Restarted Server

The server needed to be restarted to load the new help data:
```bash
killall circle
bin/circle /Users/commit2cloud/github/tempusmud/Tempuscode/sample_lib 4040 > syslog 2>&1 &
```

Server log confirmation:
```
Wed Jan 14 14:09:04 :: Booting help system.
Wed Jan 14 14:09:04 :: help top id = 10
Wed Jan 14 14:09:04 :: 10 items read from help file index
Wed Jan 14 14:09:04 :: Help system boot succeeded.
```

## Testing

Now in-game, these commands work:
```
help races
help commands
help movement
help combat
```

## Adding More Help Topics

### Method 1: In-Game (Recommended for Immortals)

If you have immortal access (level 51+), you can use the `hcollect` command:

```
hcollect create           - Create a new help topic
hcollect edit <num>       - Edit a help topic
hcollect set name <text>  - Set the topic name
hcollect set keys <words> - Set search keywords
hcollect set groups <grp> - Set which groups can see it
hcollect save             - Save changes
```

### Method 2: Manual File Creation

1. **Update the index file** (`sample_lib/text/help_data/index`):
   - Increment the top_id number on the first line
   - Add a new entry with format:
     ```
     <idnum> <groups> <counter> <flags> <owner>
     <name>
     <keywords>
     ```

2. **Create the topic file** (`sample_lib/text/help_data/####.topic`):
   - Use 4-digit zero-padded filename matching the idnum
   - First line is the idnum
   - Second line is blank
   - Remaining lines are the help text

3. **Restart the server** to load the new topics

### Example: Adding "SCORE" Help

**Add to index:**
```
11 130 0 0 0
Score Command
score stats status
```

**Create file** `sample_lib/text/help_data/0011.topic`:
```
11

SCORE
=====

Syntax: score

The SCORE command displays your character's vital statistics including:

  - Name, race, class, and level
  - Hit points, mana, and movement
  - Armor class and combat stats
  - Experience points and gold
  - Age and playing time

See also: STATUS, EQUIPMENT, INVENTORY
```

## Help Groups

Common group values (bitmask):
- `2` (0x02) = MISC
- `4` (0x04) = NEWBIE
- `8` (0x08) = SKILL
- `16` (0x10) = SPELL
- `32` (0x20) = CLASS
- `128` (0x80) = PLAYER
- `130` (0x82) = MISC + PLAYER (most common for general help)

To allow multiple groups, add the values together:
- `6` = MISC + NEWBIE
- `138` = MISC + SKILL + PLAYER

## Help Flags

- `0` = Approved, visible to all
- `1` = UNAPPROVED (invisible until approved)
- `2` = IMMHELP (only visible to immortals)
- `4` = MODIFIED (needs saving)

## Converting Existing Help Files

If you have old CircleMUD-style help files, use the Perl script:
```bash
tools/convert_helps.pl
```

This will convert flat help files to TempusMUD's indexed format.

## Important Files

- **Index:** `sample_lib/text/help_data/index`
- **Topics:** `sample_lib/text/help_data/####.topic`
- **Help Code:** `src/help/help_collection.c`, `src/help/help_item.c`
- **Help Header:** `src/include/help.h`

## In-Game Commands

**For Players:**
- `help <topic>` - View help on a topic
- `help` - View main help page

**For Immortals:**
- `hcollect list` - List all help topics
- `hcollect info` - Show help system info
- `hcollect stat <num>` - Show details of a topic
- `hcollect search <word>` - Search for topics
- `immhelp <topic>` - View immortal help
- `olchelp <topic>` - View OLC (building) help

## Next Steps

1. **Expand help topics** - Add help for all commands, skills, spells
2. **Add race-specific help** - Detailed help for each playable race
3. **Add class-specific help** - Skills and abilities for each class
4. **Add zone help** - Descriptions and tips for each zone
5. **Import CircleMUD help** - Convert and import standard CircleMUD help files

## Server Status

**Current Status:** ✅ Help system is working!

**Loaded Topics:** 10 topics
- Races, Commands, Movement, Combat (placeholder), Communication (placeholder), Equipment (placeholder), Help (placeholder), Skills (placeholder), Spells (placeholder), Classes (placeholder)

**To Add:** ~200+ standard MUD help topics recommended

## References

- Help system documentation is in the source code comments
- See `src/help/help_collection.c` for the full API
- The `tools/convert_helps.pl` script can import bulk help data
- Old help files may exist in CircleMUD documentation

---

**Fixed:** January 14, 2026  
**Status:** Operational  
**Test:** `help races` now works in-game!
