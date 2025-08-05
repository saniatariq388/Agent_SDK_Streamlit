import os
import asyncio
from agents import Agent, Runner, AsyncOpenAI, set_tracing_disabled,OpenAIChatCompletionsModel
from dotenv import load_dotenv

#----------------------------------------
load_dotenv()

#----------------------------

set_tracing_disabled(disabled=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

#-----------------------------------

client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url ="https://openrouter.ai/api/v1",
)
#---------------agent level cofiguration --------------
agent = Agent(
    name="my_agent",
    instructions="you are a helpful assistant",
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free",openai_client= client)
)

#---------------------------

# result = Runner.run_sync(agent, "hello")
# print(result.final_output)

async def main():
  result = await  Runner.run(agent, "hello")
  print(result.final_output)


#-------------
# python m async ko chalany ky liay asyncio ka module use hota jo by default hota mojood

asyncio.run(main())