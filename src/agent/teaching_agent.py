"""教学 Agent 核心模块"""
import re
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from config import Config
from src.agent.prompts import SYSTEM_PROMPT
from src.agent.constraints import BehaviorConstraint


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
        self.tools = []
        self.constraint = BehaviorConstraint()

    def chat(self, message: str) -> str:
        self.messages.append(HumanMessage(content=message))
        response = self.llm.invoke(self.messages)
        content = self._sanitize_output(response.content)

        # before_reply 约束层检查
        check_result = self.constraint.check(content)
        if not check_result['pass']:
            content = self.constraint.remediate(content, check_result)

        self.messages.append(AIMessage(content=content))
        return content.strip()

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


