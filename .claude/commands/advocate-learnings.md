# /advocate learnings

View what the Advocate has learned about your codebase over time.

## Usage

```
/advocate learnings              # Show all learnings
/advocate learnings --high       # Show only high-confidence learnings (>0.8)
/advocate learnings --recent     # Show learnings from last 7 days
/advocate learnings --file auth  # Show learnings related to auth files
```

## Instructions

Read `.claude/advocate/memory.json` and display the learnings in a formatted table:

```
ADVOCATE LEARNINGS (47 total, 31 high-confidence)

#  | Confidence | Pattern | Trigger Files | Times Applied
---|------------|---------|---------------|---------------
47 | 0.95       | Non-nullable columns without defaults break... | migrations/** | 4
46 | 0.92       | Async session dependency often missing on... | routers/*.py | 7
45 | 0.87       | Hardcoded localhost in frontend components... | frontend/** | 3
...
```

If $ARGUMENTS contains `--high`, filter to confidence > 0.8.
If $ARGUMENTS contains `--recent`, filter to last 7 days.
If $ARGUMENTS contains `--file`, filter to learnings matching the given file pattern.
