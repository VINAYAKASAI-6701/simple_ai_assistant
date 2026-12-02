from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

while True:

    user_input = input("\nAVS: ")

    if user_input.lower() in ["exit", "bye", "quit", "goodbye"]:
        print("Assistant: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        extra_body={"think": False},
        messages=messages
    )

    assistant_response = response.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    print("Assistant:", assistant_response)
