# https://github.com/anthropics/claude-agent-sdk-python/blob/main/src/claude_agent_sdk/types.py
import os
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_MODEL = os.getenv("ANTHROPIC_CLAUDE_HAIKU_3_5")

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are an expert author of haiku poetry.",
        model=ANTHROPIC_MODEL,
    )

    async for message in query(
        prompt="Write a haiku about a penguin.",
        options=options
    ):
        print(message.content)


asyncio.run(main())