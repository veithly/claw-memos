# 🧠 claw-memos

MemOS long-term memory for OpenClaw.

**You can directly throw the entire repo to OpenClaw for installation!**

## Install

```bash
git clone https://github.com/veithly/claw-memos.git
```

**Or give repo URL to OpenClaw → It will auto-install!**

## Quick Start

```bash
# Store memory
./skills/memos/scripts/remember "User prefers concise answers"

# Search memory
./skills/memos/scripts/recall "communication preferences"
```

## Scripts

| Script | Usage |
|--------|-------|
| `scripts/remember "content"` | Store a memory |
| `scripts/recall "query"` | Search memories |

## Environment (Optional)

```bash
export MEMOS_API_KEY="your-key"
export MEMOS_USER_ID="your-id"
```

Defaults to Rick's keys if not set.

## OpenClaw Integration

Copy skill:
```bash
cp -r skills/memos /home/google/clawd/skills/
```

## Notes

- Memories are stored in MemOS cloud
- Search returns facts + preferences
- Verify memories with Four-Step Verdict before use
