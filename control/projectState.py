import os
from dotenv import load_dotenv
from typing_extensions import TypedDict
from langchain_openai import ChatOpenAI


class ProjectState(TypedDict):
    # 信息管理
    messages: list

    # 项目上下文
    project_context: str
    fillter_paths: list[str]
    file_problems: list[dict]



load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    temperature=0.5,
    max_retries=5,  # 自动重试次数
    timeout=120,    # 超时时间
)