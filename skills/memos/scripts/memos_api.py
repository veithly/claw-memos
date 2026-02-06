#!/usr/bin/env python3
"""MemOS API wrapper - Simple memory storage and retrieval."""

import os
import requests
import json

# Config
API_KEY = os.getenv("MEMOS_API_KEY", "")
BASE_URL = os.getenv("MEMOS_BASE_URL", "https://memos.memtensor.cn/api/openmem/v1")
USER_ID = os.getenv("MEMOS_USER_ID", "rickyeacc")

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Token {API_KEY}"
}

def add_message(conversation_id: str, messages: list) -> dict:
    """Store conversation as memory."""
    data = {
        "user_id": USER_ID,
        "conversation_id": conversation_id,
        "messages": messages
    }
    r = requests.post(f"{BASE_URL}/add/message", headers=HEADERS, json=data)
    return r.json()

def search_memory(query: str, conversation_id: str = "current") -> dict:
    """Search relevant memories."""
    data = {
        "query": query,
        "user_id": USER_ID,
        "conversation_id": conversation_id
    }
    r = requests.post(f"{BASE_URL}/search/memory", headers=HEADERS, json=data)
    return r.json()

def remember(content: str, conversation_id: str = "current") -> dict:
    """Quick store: remember this."""
    return add_message(conversation_id, [{"role": "user", "content": content}])

def recall(query: str, conversation_id: str = "current") -> dict:
    """Quick search: what do you remember about X?"""
    return search_memory(query, conversation_id)

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    
    if cmd == "add":
        msgs = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
        print(json.dumps(add_message(sys.argv[3] if len(sys.argv) > 3 else "cli", msgs)))
    elif cmd == "search":
        print(json.dumps(search_memory(sys.argv[2] if len(sys.argv) > 2 else "")))
    elif cmd == "remember":
        print(json.dumps(remember(sys.argv[2] if len(sys.argv) > 2 else "")))
    elif cmd == "recall":
        print(json.dumps(recall(sys.argv[2] if len(sys.argv) > 2 else "")))
    else:
        print("Usage: memos.py [add|search|remember|recall] [args]")
