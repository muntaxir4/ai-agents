from claude_agent_sdk import (
    AssistantMessage,
    TextBlock,
    ToolUseBlock,
    ResultMessage,
    ToolPermissionContext,
    PermissionResultAllow,
)


def _message_helper(message):
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(block.text)  # Claude's reasoning
            elif isinstance(block, ToolUseBlock):
                print(f"Tool: {block.name} {block.input}")  # Tool being called
    elif isinstance(message, ResultMessage):
        print(f"Done: {message.subtype}")  # Final result


async def _allow_all(
    _tool_name: str, _tool_input: dict, _context: ToolPermissionContext
) -> PermissionResultAllow:
    return PermissionResultAllow()
