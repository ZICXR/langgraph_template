import traceback
from control.workflow import create_workflow
from util.colorConsole import ColorConsole
from util.getEnv import get_env
import time
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

# 系统运行与监控
class EnhancedOrchestrator:
    def __init__(self):
        ColorConsole.log_system("初始化编排器")
        
        
    async def start_project(self, resume=True):
        """启动项目"""
        initial_state = None
        if resume:  # 重头开始执行
            initial_state = {
                "messages": [],
            }
        workflow = create_workflow()
        checkpoint_db_path = get_env("CHECKPOINT_DB_PATH")
        async with AsyncSqliteSaver.from_conn_string(checkpoint_db_path) as checkpointer:
            
            self.workflow = workflow.compile(checkpointer=checkpointer)
            
            start_time = time.time()  
            try:
                config = {"recursion_limit": 100, "configurable": {"thread_id": "workflow_1"}}
                final_state = await self.workflow.ainvoke(initial_state, config=config)
                return final_state
            except Exception as e:
                print(f"执行失败: {e}")
                traceback.print_exc()  # 打印完整堆栈信息
                if hasattr(e, "exceptions"):  # ExceptionGroup 特有属性
                    print("👇 内部异常：")
                    for sub_e in e.exceptions:
                        print(" -", repr(sub_e))
                return initial_state
            finally:
                end_time = time.time()  # 📌记录结束时间
                total_seconds = end_time - start_time
                formatted_time = time.strftime("%H:%M:%S", time.gmtime(total_seconds))
                ColorConsole.log_system(f"总耗时：{formatted_time}")