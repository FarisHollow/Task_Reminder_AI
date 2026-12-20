
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from tools import add_reminder, add_task, list_reminders, list_tasks
from schema import tools

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AI_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

model = "openai/gpt-oss-120b"


user_input = input("You: ")

messages = [
    {"role": "user", "content": user_input}
]

max_steps = 4

for step in range(max_steps):

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0
    )

    message = response.choices[0].message

    if not message.tool_calls:
        print(json.dumps({
            "response": message.content
        }, indent=4))
        break

    messages.append(message.model_dump(exclude_none=True))

    for tool_call in message.tool_calls:

        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if tool_name == "add_task":
            result = add_task(arguments["title"])

        elif tool_name == "list_tasks":
            result = list_tasks()

        elif tool_name == "add_reminder":
            result = add_reminder(
                arguments["title"],
                arguments["time"]
            )

        elif tool_name == "list_reminders":
            result = list_reminders()

        else:
            result = {"error": "Unknown tool"}

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })

        print(json.dumps({
            "tool": tool_name,
            "result": result
        }, indent=4))

else:
    print(json.dumps({
        "error": "Maximum agent steps reached"
    }, indent=4))
