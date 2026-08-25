
"""文件加载与文本分割模块"""

import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class DocumentLoader:
    """加载教材文件并切分为文档块"""

    SUPPORTED_EXTENSIONS = {".md", ".txt"}

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", "。", "."],
        )

    def load_directory(self, directory: str) -> list[Document]:
        """加载目录下所有支持的教材文件"""
        documents = []
        for filename in os.listdir(directory):
            ext = os.path.splitext(filename)[1].lower()
            if ext not in self.SUPPORTED_EXTENSIONS:
                continue
            filepath = os.path.join(directory, filename)
            documents.extend(self.load_file(filepath))
        return documents

    def load_file(self, filepath: str) -> list[Document]:
        """加载单个文件并切分为文档块"""
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

        # 跳过空文件
        if not text.strip():
            return []

        chunks = self.splitter.split_text(text)
        filename = os.path.basename(filepath)
        return [
            Document(
                page_content=chunk,
                metadata={"source": filename, "chunk_index": i},
            )
            for i, chunk in enumerate(chunks)
        ]
