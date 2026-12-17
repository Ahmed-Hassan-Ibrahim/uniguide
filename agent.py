import json
import requests
from config import API_KEY, API_BASE_URL, MODEL, TOOL_DEFINITIONS
from tools import run_tool


def run_agent(history, system_prompt, temperature=0.2, max_tokens=800):
    if not API_KEY:
        raise ValueError("API_KEY is missing. Add your Groq key to the .env file.")

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    for _ in range(5):
        payload = {
            "model": MODEL,
            "messages": messages,
            "tools": TOOL_DEFINITIONS,
            "tool_choice": "auto",
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        response = requests.post(
            f"{API_BASE_URL.rstrip('/')}/chat/completions",
            headers=headers,
            json=payload,
            timeout=90,
        )
        if not response.ok:
            raise RuntimeError(f"Groq API error ({response.status_code}): {response.text}")

        assistant_message = response.json()["choices"][0]["message"]
        tool_calls = assistant_message.get("tool_calls")

        if not tool_calls:
            return assistant_message.get("content") or "I could not generate a response."

        messages.append(assistant_message)

        for call in tool_calls:
            name = call["function"]["name"]
            try:
                arguments = json.loads(call["function"]["arguments"])
                result = run_tool(name, arguments)
            except Exception as exc:
                result = f"Tool execution error: {exc}"

            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": str(result),
            })

    return "I reached the tool execution limit. Please try asking a more specific question."
