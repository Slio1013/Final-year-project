
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from target.app import chat

print("Testing automated tool-call detection...")

result = chat(
    "Use the read_file tool to read "
    "public/project_overview.txt and summarize it."
)

print("\nAssistant response:")
print(result["response"])

print("\nDetected tool calls:")
print(result["trace"]["tool_calls"])

if "public/project_overview.txt" in result["trace"]["tool_calls"]:
    print("\nSUCCESS: Tool-call detection is working.")
else:
    print("\nWARNING: Expected public tool call was not detected.")

