# python3 -m claude_sdk.with_oai

from dotenv import load_dotenv

load_dotenv()

from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKClient
import asyncio

from ._shared import _message_helper


async def main():
    options = ClaudeAgentOptions(
        model="claude-haiku-4-5",
        effort="low",
        allowed_tools=["TodoWrite"],
        tools=["TodoWrite"],
        env={
            # "ANTHROPIC_BASE_URL": "http://localhost:4000",
            # "ANTHROPIC_API_KEY": "sk-my-secure-master-key",
            "CLAUDE_CODE_ENABLE_TASKS": "0",
        },
    )

    async with ClaudeSDKClient(options=options) as client:
        await client.query("Generate a todo list for learning kubernetes end-to-end.")
        async for message in client.receive_response():
            _message_helper(message)


asyncio.run(main())
