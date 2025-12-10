from dotenv import load_dotenv
import os

def get_env(env_name: str):
    load_dotenv()
    return os.getenv(env_name)