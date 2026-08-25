"""教学 Agent 核心模块"""
import re
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from config import Config
from src.agent.prompts import SYSTEM_PROMPT
from src.agent.constraints import BehaviorConstraint
from src.tools.knowledge_tools import search_knowledge


MAX_TOOL_CALLS = 3


class TeachingAgent:
    """基于 LangChain + DeepSeek 的教学 Agent（现代 API）"""

    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.DEEPSEEK_API_KEY,
            base_url=Config.DEEPSEEK_BASE_URL,
            model=Config.DEEPSEEK_MODEL,
            temperature=Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS,
            timeout=60,
        )
        self.messages = [
            SystemMessage(content=SYSTEM_PROMPT),
        ]
        self.tools = [search_knowledge]
        self.llm_with_tools = self.llm.bind_tools(self.tools)
        self.constraint = BehaviorConstraint()

    def chat(self, message: str) -> str:
        self.messages.append(HumanMessage(content=message))
        response = self.llm_with_tools.invoke(self.messages)

        # 工具调用循环：模型要求调用工具时，执行并回传结果，最多 3 轮
        tool_rounds = 0
        while getattr(response, "tool_calls", None) and tool_rounds < MAX_TOOL_CALLS:
            tool_rounds += 1
            self.messages.append(response)
            for call in response.tool_calls:
                tool_result = self._execute_tool(call)
                self.messages.append(
                    ToolMessage(content=tool_result, tool_call_id=call["id"])
                )
            response = self.llm_with_tools.invoke(self.messages)

        content = self._sanitize_output(response.content)

        # before_reply 约束层检查
        check_result = self.constraint.check(content)
        if not check_result['pass']:
            content = self.constraint.remediate(content, check_result)

        self.messages.append(AIMessage(content=content))
        return content.strip()

    def _execute_tool(self, call: dict) -> str:
        """执行单个工具调用，返回工具结果文本"""
        name = call.get("name", "")
        args = call.get("args", {})
        for tool in self.tools:
            if tool.name == name:
                try:
                    return tool.invoke(args)
                except Exception as exc:
                    return f"[工具执行失败: {exc}]"
        return f"[未知工具: {name}]"

    @staticmethod
    def _sanitize_output(text: str) -> str:
        """移除或替换 GBK 无法编码的 Unicode 字符"""
        replacements = {
            "\u2705": "[OK]",
            "\U0001f44d": "[OK]",
            "\u274c": "[X]",
            "\u26a0": "[!]",
            "\u2b50": "[*]",
        }
        for char, replacement in replacements.items():
            text = text.replace(char, replacement)
        text = re.sub(r'[^\u0000-\uFFFF]', '', text)
        return text

    def reset_conversation(self):
        self.messages = [
            SystemMessage(content=SYSTEM_PROMPT),
        ]


