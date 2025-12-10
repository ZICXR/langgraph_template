import os
from dotenv import load_dotenv




def langSimthInit(flag: bool = False):
    if flag:
        load_dotenv()
        os.environ["LANGSMITH_TRACING"] = os.getenv("LANGSMITH_TRACING")
        os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
        os.environ["LANGSMITH_PROJECT"] = os.getenv("LANGSMITH_PROJECT")
        os.environ["LANGSMITH_ENDPOINT"] = os.getenv("LANGSMITH_ENDPOINT")
    else:
        os.environ["LANGSMITH_TRACING"] = "false"
        os.environ["LANGSMITH_API_KEY"] = ""
        os.environ["LANGSMITH_PROJECT"] = ""
        os.environ["LANGSMITH_ENDPOINT"] = ""