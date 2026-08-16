from anthropic import AsyncAnthropic
from dotenv import load_dotenv
import asyncio

load_dotenv()

_client = AsyncAnthropic()


async def main():
    question = "When would human civilization leave Milky Way Galaxy?"
    response = await _client.messages.create(
        max_tokens=200,
        system="You are a helpful assistant that explains things in simple terms.",
        messages=[
            {
                "role": "user",
                "content": question,
            },
        ],
        model="claude-haiku-4-5",
    )

    output_text = ""

    for block in response.content:
        if block.type == "text":
            output_text += block.text

    print(f"Question: {question}\n")
    print(f"Answer: {output_text}")


asyncio.run(main())
