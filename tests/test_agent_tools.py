"""Agent 工具调用闭环测试

验证 TeachingAgent 能自主决定是否调用 search_knowledge 工具：
- 概念性问题 -> 触发工具，回答结合教材内容
- 闲聊 -> 不触发工具
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent.teaching_agent import TeachingAgent
from langchain_core.messages import ToolMessage


def count_tool_messages(agent: TeachingAgent) -> int:
    return sum(1 for m in agent.messages if isinstance(m, ToolMessage))


def run_case(name: str, message: str, expect_tool: bool) -> bool:
    print(f"\n=== {name} ===")
    print(f"学生: {message}")

    agent = TeachingAgent()
    reply = agent.chat(message)
    tool_count = count_tool_messages(agent)

    print(f"工具调用次数: {tool_count}")
    if tool_count > 0:
        for m in agent.messages:
            if isinstance(m, ToolMessage):
                print(f"工具结果片段: {m.content[:120]}")
    print(f"AI 回答: {reply[:200]}")

    passed = (tool_count > 0) == expect_tool and len(reply.strip()) > 0
    print(f"结果: {'PASS' if passed else 'FAIL'}")
    return passed


def main():
    print("=" * 60)
    print("  Agent 工具调用闭环测试")
    print("=" * 60)

    cases = [
        ("概念问题 - for/while 区别", "for 循环和 while 循环有什么区别？", True),
        ("概念问题 - 装饰器", "装饰器是什么？", True),
        ("闲聊 - 打招呼", "你好", False),
    ]

    results = [run_case(*case) for case in cases]
    passed = sum(results)
    total = len(results)

    print("\n" + "=" * 60)
    print(f"  通过 {passed}/{total}")
    print("=" * 60)
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
