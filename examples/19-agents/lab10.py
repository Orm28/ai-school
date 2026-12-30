import asyncio,os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_ext.models.openai import OpenAIChatCompletionClient
async def main():
    client=OpenAIChatCompletionClient(model=os.environ["OPENAI_MODEL"])
    try:
        a=AssistantAgent("writer",client,system_message="Summarize only library closes at 18:00.")
        b=AssistantAgent("reviewer",client,system_message="Check the provided factual summary.")
        group=RoundRobinGroupChat([a,b],max_turns=2)
        print(await group.run(task="Library closes at 18:00. Summarize and check."))
    finally:
        await client.close()
asyncio.run(main())
