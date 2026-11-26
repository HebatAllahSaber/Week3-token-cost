# Week 3 task: call the Chat Completion API and calculate tokens and cost

import os
import requests
from dotenv import load_dotenv

# read the key and the model name from the .env file
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-6-luna")

if not api_key:
    print("Please add OPENAI_API_KEY to the .env file")
    exit()

url = "https://api.openai.com/v1/chat/completions"
headers = {"Authorization": "Bearer " + api_key}

# price in dollars for 1 million tokens
input_price = 0.10
output_price = 0.50

questions = [
    "What is deep learning? in one sentence",
    "What is MFCC in audio processing?one sentence",
]

total_tokens = 0
total_cost = 0

for question in questions:
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": question},
        ],
    }

    response = requests.post(url, headers=headers, json=body)

    if response.status_code != 200:
        print("Error:", response.status_code, response.text)
        break

    data = response.json()

    answer = data["choices"][0]["message"]["content"]
    input_tokens = data["usage"]["prompt_tokens"]
    output_tokens = data["usage"]["completion_tokens"]

    cost = (input_tokens * input_price + output_tokens * output_price) / 1000000

    total_tokens = total_tokens + input_tokens + output_tokens
    total_cost = total_cost + cost

    print("Question:", question)
    print("Answer:", answer)
    print("Input tokens:", input_tokens, "| Output tokens:", output_tokens)
    print(f"Cost: ${cost:.8f}")
    print("-" * 40)

print("Total tokens:", total_tokens)
print(f"Total cost: ${total_cost:.8f}")
