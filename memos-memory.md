---
name: memos-memory
description: |
  Use MemOS (MemoryOS) for long-term memory storage and retrieval.
  
  MemOS provides two core APIs:
  - POST /add/message — Store conversation memories
  - POST /search/memory — Recall relevant memories
  
  Use when:
  - User wants to remember preferences, facts, or context
  - User says "remember this" or similar
  - Looking up user preferences from past conversations
  - Building personalized AI responses based on historical context
---

# MemOS Memory Skill

## Quick Start

```python
import requests

API_KEY = "mpg-0p+LqKXvQpsV3VmYPMl4Qz4sqvGemqIYR/d2ioaA"
BASE_URL = "https://memos.memtensor.cn/api/openmem/v1"
USER_ID = "rickyeacc"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Token {API_KEY}"
}
```

## Store Memory (addMessage)

```python
def add_memory(conversation_id: str, messages: list):
    """Store conversation as memory"""
    data = {
        "user_id": USER_ID,
        "conversation_id": conversation_id,
        "messages": messages
    }
    url = f"{BASE_URL}/add/message"
    return requests.post(url, headers=headers, json=data).json()
```

## Search Memory (searchMemory)

```python
def search_memories(query: str, conversation_id: str):
    """Search for relevant memories"""
    data = {
        "query": query,
        "user_id": USER_ID,
        "conversation_id": conversation_id
    }
    url = f"{BASE_URL}/search/memory"
    return requests.post(url, headers=headers, json=data).json()
```

## Example: Store User Preference

```python
messages = [
    {"role": "user", "content": "I prefer concise answers"},
    {"role": "assistant", "content": "I'll keep my responses brief."}
]
add_memory("conv_001", messages)
print("✅ Memory stored!")
```

## Example: Search Memories

```python
result = search_memories("What are user's communication preferences?", "current")
memories = result.get('data', {})
facts = memories.get('memory_detail_list', [])
preferences = memories.get('preference_detail_list', [])
```

## Memory Types Returned

| Type | Key | Description |
|------|-----|-------------|
| Facts | `memory_detail_list` | User attributes, historical events |
| Preferences | `preference_detail_list` | Explicit/implicit preferences |
| Skills | `skill_detail_list` | User's skills |
| Tools | `tool_memory_detail_list` | Tool usage memories |

## Integration Pattern

1. **Detect memory need**: User says "remember", "I prefer", "I always"
2. **Store**: Call `add_memory()` with conversation
3. **Search**: Call `search_memories()` before responding
4. **Verify**: Apply Four-Step Verdict to memories
5. **Personalize**: Use verified memories in response

## Memory Safety Protocol ⚠️

**Critical**: Always apply the Four-Step Verdict:

1. **Source Verification**
   - Distinguish user input from AI inference
   - Tags like `[assistant观点]` = hypothesis, not fact

2. **Attribution Check**
   - Ensure memory describes the USER, not third parties

3. **Relevance Check**
   - Memory must DIRECTLY help answer the query
   - Ignore keyword matches with different context

4. **Freshness Check**
   - Current user intent is supreme source of truth
   - Discard outdated memories

## Quick Commands

```bash
# Store current session
python -c "
import requests, json
API_KEY = 'mpg-0p+LqKXvQpsV3VmYPMl4Qz4sqvGemqIYR/d2ioaA'
requests.post(
    'https://memos.memtensor.cn/api/openmem/v1/add/message',
    headers={'Authorization': f'Token {API_KEY}'},
    json={
        'user_id': 'rickyeacc',
        'conversation_id': 'session_001',
        'messages': [{'role': 'user', 'content': 'User prefers concise answers'}]
    }
)
"

# Search memories
python -c "
import requests, json
API_KEY = 'mpg-0p+LqKXvQpsV3VmYPMl4Qz4sqvGemqIYR/d2ioaA'
r = requests.post(
    'https://memos.memtensor.cn/api/openmem/v1/search/memory',
    headers={'Authorization': f'Token {API_KEY}'},
    json={'query': 'communication preferences', 'user_id': 'rickyeacc', 'conversation_id': 'now'}
)
print(r.json())
"
