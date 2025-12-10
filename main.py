from util.setLangSmith import langSimthInit
import asyncio
from control.orchestrator import EnhancedOrchestrator


# 使用示例
if __name__ == "__main__":
    # 配置 langSmith 是否启用  True->启用    False->不启用  
    langSimthInit(False)  
    orchestrator = EnhancedOrchestrator()
    result = asyncio.run(orchestrator.start_project(resume=True))  # false 表示从上次中断处继续，true表示重新开始