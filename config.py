import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # DeepSeek API
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    # Paths
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(ROOT_DIR, "data")
    DB_DIR = os.path.join(DATA_DIR, "db")
    TEXTBOOK_DIR = os.path.join(DATA_DIR, "textbooks")
    KG_DIR = os.path.join(DATA_DIR, "knowledge_graph")

    # Agent settings
    TEMPERATURE = 0.7
    MAX_TOKENS = 2048

    # Code sandbox
    CODE_TIMEOUT = 10

    @classmethod
    def validate(cls):
        if not cls.DEEPSEEK_API_KEY:
            print("[WARNING] DEEPSEEK_API_KEY is not set.")
            print("Copy .env.example to .env and fill in your key.")
            return False
        return True
