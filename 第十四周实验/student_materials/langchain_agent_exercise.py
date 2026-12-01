# 教学说明：本文件用于学生练习：使用 RunnableLambda 补全 LangChain 四步工作流。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""学生练习：使用 RunnableLambda 补全 LangChain 四步工作流。"""

from langchain_core.runnables import RunnableLambda


def build_exercise(inspect, model_patch, apply, verify):
    """依次连接四个已提供的节点函数。"""
    # TODO：使用 | 运算符把四个 RunnableLambda 连接起来。
    raise NotImplementedError
