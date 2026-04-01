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
