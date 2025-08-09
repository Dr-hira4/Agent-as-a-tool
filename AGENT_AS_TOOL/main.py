from agent import Agent, Runner
from connection import config

#Define individual translator agents

italian_agent = Agent(
    name="Italian Translator",
    instructions="Translate any english text into italian."
)

spanish_agent = Agent(
    name="Spanish Translator",
    instructions="Translate any english text into spanish."
)

french_agent = Agent(
    name="French Translator",
    instructions="Translate any english text into french."
)

#Main Agent that routes to the right translator.

translation_router = Agent(
    name="Translation Router",
    instructions=""""
    You are a translation assistant. Route the translation request to the correct language agent.
    Use the appropriate tool to convert English text into either Italian,Spanish or French based on the request. 
    """,
    tools=[
        #Convert these agents into tools.
        italian_agent.as_tool(
            tool_name="translate_to_italian",
            tool_description="Translate the user's message to Italian."
        ),
        spanish_agent.as_tool(
            tool_name="translate_to_spanish",
            tool_description="Translate the user's message to Spanish."
        ),
        french_agent.as_tool(
            tool_name="translate_to_french",
            tool_description="Translate the user's message to French."
        ),
    ]
)

#Example input
result = Runner.run_sync(translation_router, "Translate 'I Love learning' into Italian.", run_config=config)
print(result.final_output)