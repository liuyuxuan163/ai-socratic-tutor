"""Gradio Web UI"""
import gradio as gr
from src.agent.teaching_agent import TeachingAgent


_agent = None


def get_agent():
    global _agent
    if _agent is None:
        _agent = TeachingAgent()
    return _agent


def create_ui():
    agent = get_agent()

    def respond(message, history):
        response = agent.chat(message)
        return response

    with gr.Blocks(
        title="AI 自适应学伴",
    ) as demo:
        gr.Markdown("""
# AI 自适应学伴
### 基于苏格拉底教学法的 Python 编程学习助手
---
""")

        gr.ChatInterface(
            fn=respond,
            title="教学对话",
            description="输入你的 Python 学习问题，我会引导你一步步理解。",
            examples=[
                "我想学 Python 函数，但递归一直搞不懂",
                "列表推导式和普通 for 循环有什么区别？",
                "帮我理解一下什么是装饰器",
                "Python 中的 __init__ 方法有什么作用？",
            ],
        )

        with gr.Row():
            reset_btn = gr.Button("重新开始", variant="secondary", size="sm")
            tip = gr.Markdown("*提示：尝试输入一个 Python 学习问题开始对话*")

        def reset_conversation():
            agent.reset_conversation()
            return None

        reset_btn.click(fn=reset_conversation, outputs=None, queue=False)

    return demo
