import boto3
import json
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

MODEL_ID = "anthropic.claude-v2"

def generate_response(prompt):
    body = json.dumps({
        "prompt": f"\n\nHuman: {prompt}\n\nAssistant:",
        "max_tokens_to_sample": 300,
        "temperature": 0.7
    })

    response = bedrock.invoke_model(
        body=body,
        modelId=MODEL_ID,
        contentType="application/json",
        accept="application/json"
    )

    response_body = json.loads(response["body"].read())
    return response_body["completion"]

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message")

    reply = generate_response(user_input)
    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(debug=True)