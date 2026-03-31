import anthropic

client = anthropic.Anthropic(
    api_key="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"   # or use env variable
)

response = client.messages.create(
    model="claude-3-haiku-latest",
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Hello Claude"}
    ]
)

for block in response.content:
    if block.type == "text":
        print(block.text)