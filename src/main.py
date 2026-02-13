import json
import boto3
from elasticsearch import Elasticsearch
import logging
import os


if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    filename="logs/chatbot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


logger = logging.getLogger(__name__)

# Elastic Search UI in local
es = Elasticsearch("http://localhost:9200")

# ---------- Bedrock ----------
bedrock = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)


def search_elasticsearch(user_input):

    # If single word → allow wildcard search
    if " " not in user_input.strip():

        query_dsl = {
            "query": {
                "simple_query_string": {
                    "query": f"*{user_input}*",
                    "fields": ["*"],
                    "default_operator": "and"
                }
            }
        }

    else:
        # Multi-field fuzzy search
        query_dsl = {
            "query": {
                "multi_match": {
                    "query": user_input,
                    "fields": ["*"],
                    "fuzziness": "AUTO"
                }
            }
        }
    logger.info(f"Generated DSL: {json.dumps(query_dsl)}")

    #print("\nGenerated DSL:", json.dumps(query_dsl, indent=2))

    response = es.search(
        index="users",
        body=query_dsl
    )
   
    logger.info(f"Response DSL: {response}")

    hits = response["hits"]["hits"]

    return [hit["_source"] for hit in hits]


# ---------- Generate Final Answer Using Claude ----------
def generate_final_answer(context, question):

    prompt = f"""
You are a helpful assistant.

Here is the data retrieved from the database:
{context}

Answer the user's question clearly and naturally:
{question}
"""

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 300,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    result = json.loads(response["body"].read())

    return result["content"][0]["text"]


# ---------- Main Chat Loop ----------
while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    try:
        results = search_elasticsearch(question)
        print("Result :- ")
        print(results)

        if results:
            context = "\n".join([str(r) for r in results])
            logger.info(f"Context :- {context}")
            answer = generate_final_answer(context, question)
            print("\nBot:", answer)
        else:
            print("\nBot: No matching data found.")

    except Exception as e:
        print("Error:", e)