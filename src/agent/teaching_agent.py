"""教学 Agent 核心模块"""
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
        return response.strip()

    def reset_conversation(self):
        self.memory.clear()
