import ollama

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {
            "role": "system",
            "content": "You are a friendly AI tutor."
        },
        {
            "role": "user",
            "content": "Explain RAG in simple terms."
        }
    ]
)

print("LOCAL OLLAMA AI RESPONSE:")
print(response["message"]["content"])