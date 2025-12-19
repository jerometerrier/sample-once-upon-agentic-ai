from strands import Agent
from dotenv import load_dotenv

import os
load_dotenv()


# TODO: Add debug logging to see what your agent is thinking
import logging
# Configure the root strands logger
logging.getLogger("strands").setLevel(logging.DEBUG)

# Add a handler to see the logs
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)
# TODO: Create the agent with the following system prompt: "You are a game master for a Dungeon & Dragon game"

# TODO: Summon your agent with a basic incantation such as "Hi, I am an advanturer ready for adventure!"

agent = Agent(
    system_prompt="You are a game master for a Dungeon & Dragon game",
    model=os.getenv('MODEL_ID')
)

agent('Hi, I am an advanturer ready for adventure!')
