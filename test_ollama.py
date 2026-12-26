import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {
            "role": "user",
            "content": (
                "Explain Model Context Protocol (MCP) "
                "and give one enterprise integration example."
            )
        }
    ],
    "stream": False
}

request = urllib.request.Request(
    OLLAMA_URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request, timeout=180) as response:
    result = json.loads(response.read().decode("utf-8"))

print("\nMODEL:", result["model"])
print("\nAI RESPONSE:\n")
print(result["message"]["content"])
print("\nSUCCESS:", result["done"])