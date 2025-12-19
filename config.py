from dotenv import load_dotenv
import logging
# Configure the root strands logger


def config():
    logging.getLogger("strands").setLevel(logging.DEBUG)

    # Add a handler to see the logs
    logging.basicConfig(
        format="%(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler()]
)
    load_dotenv()
