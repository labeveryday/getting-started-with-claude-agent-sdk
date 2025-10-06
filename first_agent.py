import anyio
from claude_agent_sdk import query


async def main():
    async for message in query(prompt="Tell me a joke about a penguin."):
        print("The answer is:")
        print(message)


anyio.run(main)