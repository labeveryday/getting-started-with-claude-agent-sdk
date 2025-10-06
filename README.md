# getting-started-with-claude-agent-sdk
This is a repo to try out the Claude Code Agent SDK

To install: `pip install claude-agent-sdk`

First agent: 

```
import anyio
from claude_agent_sdk import query

async def main():
    async for message in query(prompt="What is 2 + 2?"):
        print(message)

anyio.run(main)
```