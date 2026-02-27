# /advocate stats

View review history and safety statistics.

## Usage

```
/advocate stats
```

## Instructions

Read `.claude/advocate/memory.json` and display statistics:

```
ADVOCATE STATS

Reviews:
  Total reviews:           147
  Last 7 days:             12
  Last 30 days:            43

Scores:
  🟢 SAFE:                 89 (60.5%)
  🟡 REVIEW:               41 (27.9%)
  🔴 BLOCK:                17 (11.6%)

War Rooms:
  Total activations:       23
  Unanimous agreement:     15 (65.2%)
  Split decisions:          8 (34.8%)

Learnings:
  Total accumulated:       81
  High confidence (>0.8):  47
  Applied in reviews:      156 times

Top Issue Categories:
  1. Missing error handling     (14 catches)
  2. Database migration issues  (11 catches)
  3. Auth/security gaps         (8 catches)
  4. Import/dependency breaks   (7 catches)
  5. Type mismatches            (5 catches)

False Positive Rate:
  Month 1:  ~22%
  Month 2:  ~12%
  Month 3:  ~5%
  Trend:    📉 Improving (learning system working)
```

If `.claude/advocate/memory.json` doesn't exist, show:
```
No review history found. Run /advocate review to get started.
```
