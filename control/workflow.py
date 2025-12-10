from control.projectState import ProjectState
from langgraph.graph import StateGraph, START, END
from util.colorConsole import ColorConsole
from agent.initAgent import InitAgent


def create_workflow():
    """创建工作流"""
    ColorConsole.log_system("创建项目分析工作流")
    workflow = StateGraph(ProjectState)

    # 实例化智能体
    init = InitAgent()

    # 添加节点
    workflow.add_node("init", init.init)
    
    # 定义工作流
    workflow.add_edge(START, "init")
    workflow.add_edge("init", END)

    return workflow