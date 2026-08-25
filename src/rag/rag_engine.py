
"""RAG 知识检索引擎"""

import os
import shutil
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

from src.rag.document_loader import DocumentLoader


_EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


class RAGEngine:
    """基于 ChromaDB 的教材知识检索引擎"""

    def __init__(self, persist_dir: str = "data/rag_store"):
        self.persist_dir = persist_dir
        self.vector_store = None
        self._initialized = False
        self._embedding = HuggingFaceEmbeddings(model_name=_EMBEDDING_MODEL)

    def _ensure_vector_store(self):
        if self._initialized:
            return
        if os.path.isdir(self.persist_dir) and os.listdir(self.persist_dir):
            self.vector_store = Chroma(
                persist_directory=self.persist_dir,
                collection_name="textbooks",
                embedding_function=self._embedding,
            )
        else:
            self.vector_store = Chroma(
                persist_directory=self.persist_dir,
                collection_name="textbooks",
                embedding_function=self._embedding,
            )
        self._initialized = True

    def index_documents(self, textbook_dir: str) -> dict:
        loader = DocumentLoader(chunk_size=250, chunk_overlap=30)
        documents = loader.load_directory(textbook_dir)
        if not documents:
            return {"indexed": 0, "message": "目录中未找到支持的教材文件"}
        self._ensure_vector_store()
        ids = self.vector_store.add_documents(documents)
        return {"indexed": len(documents), "chunks": len(ids)}

    def search_knowledge(self, query: str, top_k: int = 3) -> list[dict]:
        self._ensure_vector_store()
        if not self._initialized or not self.vector_store:
            return []
        results = self.vector_store.similarity_search_with_score(query, k=top_k)
        return [{"content": doc.page_content, "source": doc.metadata.get("source", ""), "chunk": doc.metadata.get("chunk_index", 0), "score": round(float(score), 4)} for doc, score in results]

    def reset_index(self):
        self._initialized = False
        self.vector_store = None
        if os.path.exists(self.persist_dir):
            shutil.rmtree(self.persist_dir)

    def stats(self) -> dict:
        self._ensure_vector_store()
        if self.vector_store is None:
            return {"status": "empty"}
        try:
            count = self.vector_store._collection.count()
            return {"status": "ready", "documents": count}
        except Exception:
            return {"status": "error"}
from src.rag.document_loader import DocumentLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
