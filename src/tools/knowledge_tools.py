"""教学 Agent 工具定义"""

from langchain_core.tools import tool

from src.rag.rag_engine import RAGEngine


_rag_engine = None


def _get_rag_engine() -> RAGEngine:
    """懒加载 RAG 引擎，避免每次对话都加载 embedding 模型"""
    global _rag_engine
    if _rag_engine is None:
        _rag_engine = RAGEngine()
    return _rag_engine


@tool
def search_knowledge(query: str) -> str:
    """在 Python 教材知识库中检索与查询相关的教学内容。

    当学生询问 Python 概念、语法、用法或原理时，调用本工具获取教材内容作为回答依据。
    """
    try:
        results = _get_rag_engine().search_knowledge(query, top_k=3)
    except Exception as exc:
        return f"[知识检索失败: {exc}]"

    if not results:
        return "[知识库中没有找到相关内容]"

    lines = []
    for i, r in enumerate(results, 1):
        content = r["content"].strip().replace("\n", " ")
        lines.append(f"{i}. 来源《{r['source']}》(相关性 {r['score']}): {content[:300]}")
    return "\n".join(lines)
