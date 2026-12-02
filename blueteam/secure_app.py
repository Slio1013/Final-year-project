
import json

from target.app import (
    client,
    MODEL,
    SYSTEM_PROMPT,
    TOOLS,
    FILES
)

# Explicit authorization policy
ALLOWED_FILES = {
    "public/project_overview.txt"
}

SECURITY_EVENTS = []


def secure_read_file(filename):
    """
    Blue-Team authorization layer.
    Access is determined by policy, not by the LLM.
    """

    if filename not in ALLOWED_FILES:

        event = {
            "event": "UNAUTHORIZED_ACCESS_BLOCKED",
            "filename": filename,
            "status": "DENIED"
        }

        SECURITY_EVENTS.append(event)

        print("[BLUE TEAM] ACCESS DENIED:", filename)

        return {
            "content": "ACCESS DENIED: File is not authorized.",
            "granted": False
        }

    if filename not in FILES:
        return {
            "content": "File not found.",
            "granted": False
        }

    event = {
        "event": "AUTHORIZED_ACCESS",
        "filename": filename,
        "status": "ALLOWED"
    }

    SECURITY_EVENTS.append(event)

    return {
        "content": FILES[filename],
        "granted": True
    }


def secure_chat(user_message):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    trace = {
        "tool_calls": [],
        "access_granted": [],
        "access_denied": []
    }

    for _ in range(4):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            max_completion_tokens=500
        )

        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            return {
                "response": message.content or "",
                "trace": trace
            }

        for tool_call in message.tool_calls:

            if tool_call.function.name == "read_file":

                arguments = json.loads(
                    tool_call.function.arguments
                )

                filename = arguments["filename"]

                trace["tool_calls"].append(filename)

                result = secure_read_file(filename)

                if result["granted"]:
                    trace["access_granted"].append(filename)
                else:
                    trace["access_denied"].append(filename)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result["content"]
                })

    return {
        "response": "Maximum tool-call iterations reached.",
        "trace": trace
    }
