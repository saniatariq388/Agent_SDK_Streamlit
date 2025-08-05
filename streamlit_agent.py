# import os
# from dotenv import load_dotenv
# from agents import Agent, Runner, set_tracing_disabled, AsyncOpenAI, OpenAIChatCompletionsModel
# import streamlit as st
# import asyncio

# #---------------------------
# load_dotenv()
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# set_tracing_disabled(disabled=True)
# #----------------------------

# client = AsyncOpenAI(
#     api_key=GEMINI_API_KEY,
#     base_url="https://openrouter.ai/api/v1",
# )
# #---------------------------------------
# agent = Agent(
#     name="task_agent",
#     instructions="I can perform tasks based on your input.",
#     model=OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free", openai_client=client)
# )

# #-------------------------

# st.title("Simple Agent SDK Streamlit App")
# st.write("Use this app to interact with an agent that performs tasks based on your input.")

# def get_input():
#     return st.text_input("Enter your request: ")

# user_input = get_input()

# # This function is now async
# async def run_agent_task(agent, user_input):
#     res = await Runner.run(agent, user_input)  # Running the agent asynchronously
#     return res.final_output

# # Run the async task using asyncio
# if user_input:
#     result = asyncio.run(run_agent_task(agent, user_input))
#     st.write("Agent Response:")
#     st.write(result)


#---------------------------------








import os
from dotenv import load_dotenv
from agents import Agent, Runner, set_tracing_disabled, AsyncOpenAI, OpenAIChatCompletionsModel
import streamlit as st
import asyncio

#---------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
set_tracing_disabled(disabled=True)
#----------------------------

client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)
#---------------------------------------
agent = Agent(
    name="task_agent",
    instructions="I can perform tasks based on your input.",
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free", openai_client=client)
)

#-------------------------

st.title("Simple Agent SDK Streamlit App")
st.write("Use this app to interact with an agent that performs tasks based on your input.")

def get_input():
    return st.text_input("Enter your request: ")

user_input = get_input()

# This function is async and will be called within the event loop
async def run_agent_task(agent, user_input):
    res = await Runner.run(agent, user_input)  # Running the agent asynchronously
    return res.final_output

# Function to create the event loop manually within Streamlit
def run_async_task(agent, user_input):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    result = loop.run_until_complete(run_agent_task(agent, user_input))
    return result

# Run the async task using the helper function
if user_input:
    result = run_async_task(agent, user_input)
    st.write("Agent Response:")
    st.write(result)
