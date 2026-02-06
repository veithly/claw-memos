---
name: memos-memory
description: |
  MemOS (MemoryOS) integration for long-term memory storage and retrieval.
  
  Provides two core APIs:
  - POST /add/message — Store conversation memories
  - POST /search/memory — Recall relevant memories
  
  Use when:
  - User wants to remember preferences or context
  - Looking up user context from past conversations
  - Building personalized AI responses
---

# MemOS Memory Integration

Store and retrieve long-term memories using MemOS cloud service.

## Quick Start

```python
import requests

API_KEY = "your-api-key"
BASE_URL = "https://memos.memtensor.cn/api/openmem/v1"
USER_ID = "your-user-id"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Token {API_KEY}"
}
```

## Store Memory

```python
def add_memory(conversation_id: str, messages: list):
    """Store conversation as memory"""
    data = {
        "user_id": USER_ID,
        "conversation_id": conversation_id,
        "messages": messages
    }
    return requests.post(
        f"{BASE_URL}/add/message",
        headers=headers,
        json=data
    ).json()
```

## Search Memories

```python
def search_memories(query: str):
    """Search for relevant memories"""
    return requests.post(
        f"{BASE_URL}/search/memory",
        headers=headers,
        json={
            "query": query,
            "user_id": USER_ID,
            "conversation_id": "current"
        }
    ).json()
```

## Example

```python
# Store preference
add_memory("session_001", [
    {"role": "user", "content": "I prefer concise answers"}
])

# Search later
result = search_memories("communication preferences")
facts = result['data']['memory_detail_list']
prefs = result['data']['preference_detail_list']
```

## Response Format

| Key | Type | Description |
|-----|------|-------------|
| `memory_detail_list` | list | Factual memories |
| `preference_detail_list` | list | User preferences |

## Memory Safety ⚠️

Apply Four-Step Verdict before using memories:
1. Source verification (user vs AI)
2. Attribution check (user vs third party)
3. Relevance check (direct help)
4. Freshness check (current intent)

## References

- [MemOS Docs](https://memos-docs.openmem.net/)
- [Full Guide](https://github.com/veithly/claw-memos)
