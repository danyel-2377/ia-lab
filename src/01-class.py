from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    messages=[
        {"role": "user", "content": "Write a short story about a robot learning to dance."}
    ]
)

for block in response.content:
    print(block.type)
text = "".join(b.text for b in response.content if b.type == "text")

print(text)
print(response.stop_reason)
print(response.usage.input_tokens)
print(response.usage.output_tokens)