---
name: memos
description: |
  MemOS long-term memory for OpenClaw. Use scripts/remember to store, scripts/recall to search.
  
  Triggers: "remember this", "what do you remember", "store memory", "search memory"
---

# MemOS Memory

Store and recall memories with simple scripts.

## Quick

```bash
# Store
./remember "User prefers concise answers"

# Search  
./recall "communication preferences"
```

## Scripts

| Script | Usage |
|--------|-------|
| `scripts/remember` | Store content: `./remember "remember this"` |
| `scripts/recall` | Search memories: `./recall "query"` |
| `scripts/memos_api.py` | Full Python API |

## Environment

```bash
export MEMOS_API_KEY="your-key"
export MEMOS_USER_ID="your-id"
```

Default: Uses Rick's keys if not set.

## Response

- `memory_detail_list`: Factual memories
- `preference_detail_list`: User preferences

## Safety

Verify memories before use:
1. Source (user vs AI)
2. Attribution (user vs third party)
3. Relevance (direct help)
4. Freshness (current intent)
