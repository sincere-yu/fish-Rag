"""配置管理"""
import os
from dotenv import load_dotenv

load_dotenv()

# LLM 配置 (白山智算)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-aVzAOWp5XEz50hYtD6C04eA050E74a209936D6CdB973E3E1")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.edgefn.net/v1")

# 服务配置
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))

# 对话配置
MAX_CONTEXT_TURNS = 20  # 最大上下文轮次

# Embedding 服务配置（支持 BGE 或 Ollama）
EMBEDDER_TYPE = os.getenv("EMBEDDER_TYPE", "ollama")  # "bge" 或 "ollama"
OLLAMA_API_BASE = os.getenv("OLLAMA_API_BASE", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "nomic-embed-text")
BGE_API_BASE = os.getenv("BGE_API_BASE", "http://localhost:8001")
BGE_MODEL = os.getenv("BGE_MODEL", "bge-large-zh")

# Chroma 向量数据库配置
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./data/chroma")
