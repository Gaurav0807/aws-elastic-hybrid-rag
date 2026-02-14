import json
import boto3

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

def generate_final_answer(messages):
    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 300,
        "messages": messages
    }

    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    result = json.loads(response["body"].read())
    return result["content"][0]["text"]


chat_history = []

while True:
    user_input = input("You :- ")

    if user_input.lower() == "exit":
        break

    chat_history.append({
        "role": "user",
        "content": [
            {"type": "text", "text": user_input}
        ]
    })

    result = generate_final_answer(chat_history)

    chat_history.append({
        "role": "assistant",
        "content": [
            {"type": "text", "text": result}
        ]
    })

    print("AI :-", result)

print(chat_history)
