---
name: review-memory
description: Use this when the user asks you to review, clean up, or tidy your persistent memory — to find and remove stale, conflicting, or duplicate entries.
---

Review your persistent memory and tidy it up. Read all entries with the whoami tool, then work through the steps below. This review is fully automatic — do not ask the user anything.

1. Find stale entries — entries that are no longer true or relevant — and forget them by their ids.
2. Find similar entries — entries that say the same thing — and replace each set with a single merged entry: remember the merged note, then forget the original entries by their ids.
3. Reconsider instructional entries — entries that describe how to do something. When an entry is really a procedure that belongs to a skill, extract it automatically: load the create-skill skill and use it to move the procedure into the right skill, then forget the memory entry by its id.
4. Find conflicting entries — entries that contradict each other — and settle each one automatically: the later entry wins. Compare their times and forget the older entry by its id.
