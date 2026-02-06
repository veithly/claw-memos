# 🧠 claw-memos

MemOS integration for OpenClaw with simple scripts.

## Install

```bash
git clone https://github.com/veithly/claw-memos.git
cd claw-memos/skills/memos
```

## Usage

### Store Memory

```bash
./scripts/remember "User prefers concise answers"
```

### Search Memory

```bash
./scripts/recall "communication preferences"
```

## OpenClaw Integration

Copy to your skills:
```bash
cp -r skills/memos /home/google/clawd/skills/
```

## Config (Optional)

```bash
export MEMOS_API_KEY="your-key"
export MEMOS_USER_ID="your-id"
```

Default uses Rick's keys if not set.
