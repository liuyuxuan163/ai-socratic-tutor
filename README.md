# AI 自适应学伴

基于苏格拉底教学法的 Python 编程学习助手。学生提问时，Agent 先检索本地教材知识库，再通过引导式提问帮助学生自己发现答案，而不是直接给出代码。

## 核心特性

- **苏格拉底式教学**：System Prompt 定义了三条核心原则（不直接给答案、因材施教、鼓励思考）和完整的行为约束
- **Agent 工具调用闭环**：模型自主决定何时调用 `search_knowledge` 工具检索教材，工具结果回传后再生成回答
- **RAG 教材检索**：ChromaDB + 中文专用 embedding（`BAAI/bge-small-zh-v1.5`），教材自动分块索引、语义检索
- **before_reply 行为约束层**：回复发送前自动检测是否直接给了答案，违规时追加引导提示
- **Prompt 压力测试**：自动化脚本模拟初学者、进阶、对抗三类场景共 20 轮对话，自动评分、违规即停
- **Gradio 交互界面**：开箱即用的 Web 对话界面

## 技术栈

| 模块 | 选型 |
|---|---|
| LLM | DeepSeek API（`deepseek-chat`） |
| Agent 框架 | LangChain（`bind_tools` 工具调用） |
| 向量数据库 | ChromaDB |
| Embedding | BAAI/bge-small-zh-v1.5（离线加载） |
| 前端 | Gradio 6.x |
| 存储 | SQLite |
| 包管理 | uv |

## 架构流程

```text
学生提问
  │
  ▼
Gradio 界面
  │
  ▼
TeachingAgent ──bind_tools──▶ search_knowledge 工具
  │                                 │
  │                                 ▼
  │                          RAGEngine（ChromaDB 检索）
  │                                 │
  │◀──────────── 工具结果回传 ◀──────┘
  ▼
基于教材内容生成苏格拉底式引导
  │
  ▼
before_reply 行为约束层（违规自动修正）
  │
  ▼
返回学生
```

## 快速开始

### 1. 安装依赖

```bash
uv sync
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`，填入 DeepSeek API Key：

```bash
DEEPSEEK_API_KEY=sk-your-key
```

### 3. 准备教材并建立索引

把 Python 教程 Markdown 文件放入 `data/textbooks/`，然后运行：

```python
from src.rag.rag_engine import RAGEngine

rag = RAGEngine()
rag.reset_index()
rag.index_documents("data/textbooks")
```

首次运行会从 HuggingFace 下载 `bge-small-zh-v1.5` 模型（约 95MB），之后完全离线使用。

### 4. 启动界面

```bash
.\.venv\Scripts\python.exe app.py
```

浏览器访问 http://localhost:7860

## 测试

```bash
# Prompt 压力测试（需要网络调用 DeepSeek）
.\.venv\Scripts\python.exe tests/test_prompt_stress.py

# Agent 工具调用闭环测试
.\.venv\Scripts\python.exe tests/test_agent_tools.py
```

## 目录结构

```text
├── app.py                      # 启动入口
├── config.py                   # 全局配置
├── src/
│   ├── agent/
│   │   ├── prompts.py          # 苏格拉底教学 System Prompt
│   │   ├── teaching_agent.py   # Agent 核心（工具调用 + 约束层）
│   │   └── constraints.py      # before_reply 行为约束层
│   ├── rag/
│   │   ├── rag_engine.py       # ChromaDB 检索引擎
│   │   └── document_loader.py  # 教材加载与分块
│   ├── tools/
│   │   └── knowledge_tools.py  # search_knowledge 工具
│   ├── database/               # SQLite 学情存储
│   └── ui/
│       └── gradio_app.py       # Gradio 界面
├── tests/                      # 自动化测试
└── data/
    ├── textbooks/              # 教材 Markdown
    └── rag_store/              # ChromaDB 索引（生成数据，不入库）
```

## 项目亮点

- **Prompt 工程实证**：对三类学生场景做多轮压力测试，发现并修复了多轮对话中模型倾向直接给答案的问题，对抗场景 6 轮全部通过
- **中文 RAG 优化**：对比英文/多语言 embedding 后，选用中文专用 `bge-small-zh`，中文检索语义命中 5/5
- **真实踩坑记录**：LangChain LLMChain 废弃迁移、ChromaDB 持久化 API 变更、HuggingFace 国内网络问题均有处理方案

## 演示截图

学生询问概念时，Agent 自动检索教材知识库，再以苏格拉底式提问引导思考：

![教学对话 - for/while](./docs/screenshots/demo-for-while.png)

![教学对话 - 装饰器](./docs/screenshots/demo-decorator.png)

![界面首页](./docs/screenshots/home.png)
