"""教学 Agent 核心模块"""
import re
from langchain_openai import ChatOpenAI
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import LLMChain
from langchain_classic.prompts import PromptTemplate

from config import Config
from src.agent.prompts import SYSTEM_PROMPT


class TeachingAgent:
    """基于 LangChain + DeepSeek 的教学 Agent"""

    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.DEEPSEEK_API_KEY,
            base_url=Config.DEEPSEEK_BASE_URL,
            model=Config.DEEPSEEK_MODEL,
            temperature=Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS,
            timeout=60,
        )
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=False,
        )
        self.tools = []
        self.chain = self._init_chain()

    def _init_chain(self):
        prompt = PromptTemplate(
            template="{chat_history}\nHuman: {input}\nAssistant: ",
            input_variables=["chat_history", "input"],
        )
        return LLMChain(
            llm=self.llm,
            prompt=prompt,
            memory=self.memory,
            verbose=False,
        )

    def chat(self, message: str) -> str:
        response = self.chain.run(
            input=SYSTEM_PROMPT + "\n\n" + message,
        )
        # 过滤可能导致 GBK 编码错误的 emoji 和特殊字符
        response = self._sanitize_output(response)
        return response.strip()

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
        # 移除剩余的其他 BMP 范围外的字符（如 emoji）
        text = re.sub(r'[^\u0000-\uFFFF]', '', text)
        return text

    def reset_conversation(self):
        self.memory.clear()
