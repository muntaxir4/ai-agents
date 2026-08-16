from openai import AsyncOpenAI
import asyncio
from dotenv import load_dotenv

load_dotenv()

_client = AsyncOpenAI()


async def main():
    question = "When would human civilization leave Milky Way Galaxy?"
    response = await _client.responses.create(
        model="gpt-4.1-mini",
        instructions="You are a helpful assistant that explains things in simple terms.",
        input=[
            {
                "role": "user",
                "content": question,
            }
        ],
    )

    print(f"Question: {question}\n")
    print(f"Answer: {response.output_text}")


asyncio.run(main())
