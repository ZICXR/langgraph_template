from control.projectState import ProjectState, llm

class InitAgent:
    """
    根据配置文件 识别模块之间的调用关系 分模块完成任务
    """
    def __init__(self):
        self.llm = llm
                
    async def init(self, state: ProjectState) -> ProjectState:
        messages = [{"role": "user", "content": "你好"}]
        ans = await self.llm.ainvoke(messages)
        print(ans.content)
        return state

