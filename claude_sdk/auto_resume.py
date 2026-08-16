from dotenv import load_dotenv

load_dotenv()
import asyncio
from claude_agent_sdk import (
    ClaudeAgentOptions,
    ClaudeSDKClient,
)
from ._shared import _message_helper


async def main():
    # Agentic loop: streams messages as Claude works

    # 1. Define your options at the top
    options = ClaudeAgentOptions(
        allowed_tools=["Read", "Edit", "Glob"],
        permission_mode="acceptEdits",
        model="claude-haiku-4-5",
    )

    # 2. Open a session using ClaudeSDKClient as an async context manager
    async with ClaudeSDKClient(options=options) as client:

        print("--- First Turn ---")
        # Send the first prompt
        await client.query(
            "Review example_file.py for bugs that would cause crashes. Fix any issues you find."
        )

        # Stream the response
        async for message in client.receive_response():
            _message_helper(message)

        print("\n--- Second Turn ---")
        # Send a follow-up prompt. The client remembers the file it just fixed!
        await client.query("Create a test file that tests the functions in file.py")

        async for message in client.receive_response():
            _message_helper(message)


asyncio.run(main())
