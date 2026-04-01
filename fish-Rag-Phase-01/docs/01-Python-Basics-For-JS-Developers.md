# Python 基础速览（JavaScript 开发者指南）

> 本文用你熟悉的 JavaScript 概念，对比讲解 Python 基础

---

## 基础对照表

| JavaScript | Python | 说明 |
|------------|--------|------|
| `const x = 1` | `x = 1` | Python 变量默认不可重定向 |
| `let x = 1` | `x = 1` | 可变变量（Python 所有变量都可变） |
| `function fn() {}` | `def fn():` | 函数定义 |
| `async function fn() {}` | `async def fn():` | 异步函数 |
| `await promise` | `await coro` | 等待协程 |
| `import { x } from 'mod'` | `from mod import x` | 导入 |
| `import * as mod from 'mod'` | `import mod` | 命名空间导入 |
| `const obj = {}` | `obj = {}` | 字典（类似 JS 对象） |
| `const arr = []` | `arr = []` | 列表（类似 JS 数组） |
| `array.map(x => x*2)` | `[x*2 for x in arr]` | 列表推导式 |
| `array.filter(x => x>0)` | `[x for x in arr if x>0]` | 过滤推导式 |
| `class Foo { constructor() {} }` | `class Foo: def __init__(self):` | 类定义 |
| `this.x` | `self.x` | 实例属性 |
| `=>` 箭头函数 | `lambda x: x*2` | 匿名函数 |
| `yield` | `yield` | 生成器 |
| `for (const x of arr) {}` | `for x in arr:` | 遍历 |
| `for (const [k,v] of obj.entries()) {}` | `for k,v in obj.items():` | 遍历字典 |
| `JSON.stringify()` | `json.dumps()` | 序列化 |
| `JSON.parse()` | `json.loads()` | 反序列化 |
| `obj.key` / `obj["key"]` | `obj["key"]` | 访问属性 |
| `typeof x` | `type(x)` | 类型查询 |
| `x => x*2` | `lambda x: x*2` | 单行函数 |
| `...spread` | `**unpack` | 解包 |
| `{...obj1, ...obj2}` | `{**dict1, **dict2}` | 字典合并 |
| `fn(...args)` | `fn(**kwargs)` | 关键字参数 |
| `try {} catch(e) {}` | `try: except Exception as e:` | 异常处理 |
| `throw new Error()` | `raise Exception()` | 抛出异常 |
| `===` | `==` | Python 用 `is` 做身份比较 |

---

## 1. 变量与类型

```python
# 字符串
name = "Fish-RAG"
name = '也可以用单引号'

# 数字
age = 25
price = 19.99

# 布尔
is_active = True    # 注意大写！
is_deleted = False

# 列表（类似 JS 数组）
fruits = ["apple", "banana", "orange"]
fruits.append("grape")          # push
fruits[0]                       # "apple"
fruits[-1]                      # "grape" (倒数第一个)
fruits[1:3]                     # ["banana", "orange"] (切片)

# 字典（类似 JS 对象）
user = {
    "name": "张三",
    "age": 25,
    "active": True
}
user["name"]                    # "张三"
user.get("gender", "未知")       # "未知" (默认值)

# None（类似 JS null）
result = None

# 类型注解（可选，增强可读性）
name: str = "张三"
age: int = 25
scores: list[int] = [90, 85, 88]
```

---

## 2. 函数

```python
# 基本函数
def greet(name):
    return f"Hello, {name}!"

# 默认参数
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("World")                          # "Hello, World!"
greet("World", "Hi")                    # "Hi, World!"

# 关键字参数（类似 JS 的解构赋值）
def create_user(name, age, role="user"):
    return {"name": name, "age": age, "role": role}

create_user(name="张三", age=25)         # 指定参数名
create_user(**{"name": "李四", "age": 30})  # ** 解包字典

# 匿名函数（lambda）
square = lambda x: x ** 2
square(5)                               # 25

# 异步函数
import asyncio

async def fetch_data():
    await asyncio.sleep(1)              # 模拟等待
    return {"data": "hello"}

# 调用异步函数
result = asyncio.run(fetch_data())
```

---

## 3. 列表推导式（重要！）

```python
numbers = [1, 2, 3, 4, 5]

# 映射（map）
squared = [x ** 2 for x in numbers]
# [1, 4, 9, 16, 25]

# 过滤（filter）
evens = [x for x in numbers if x % 2 == 0]
# [2, 4]

# 映射 + 过滤
result = [x ** 2 for x in numbers if x > 2]
# [9, 16, 25]

# 嵌套列表推导
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [x for row in matrix for x in row]
# [1, 2, 3, 4, 5, 6]

# 字典推导式
words = ["apple", "banana", "cherry"]
word_lengths = {word: len(word) for word in words}
# {"apple": 5, "banana": 6, "cherry": 6}
```

---

## 4. 类与对象

```python
class Conversation:
    """对话会话类"""

    # 类变量（类似 JS static）
    total_count = 0

    def __init__(self, session_id=None):
        """
        构造函数（类似 JS constructor）
        self = JS 的 this
        """
        self.session_id = session_id or "default-id"
        self.messages = []             # 实例变量
        Conversation.total_count += 1  # 访问类变量

    def add_message(self, role, content):
        """
        实例方法
        第一个参数必须是 self
        """
        self.messages.append({
            "role": role,
            "content": content
        })
        return self                    # 支持链式调用

    def get_context(self, max_turns=10):
        """返回指定数量的历史消息"""
        return self.messages[-max_turns:]

    def __str__(self):
        """字符串表示，类似 JS toString()"""
        return f"Conversation({self.session_id}, {len(self.messages)} messages)"


# 使用类
conv = Conversation("abc123")
conv.add_message("user", "你好").add_message("assistant", "你好！")
context = conv.get_context(5)
print(conv)  # Conversation(abc123, 2 messages)
```

---

## 5. 异常处理

```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"除数不能为零: {e}")
except Exception as e:
    print(f"其他错误: {e}")
else:
    print("没有异常时执行")
finally:
    print("无论是否有异常都执行")

# 主动抛出异常
def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b
```

---

## 6. 异步编程

```python
import asyncio

# async def = JS async function
async def fetch_user(user_id):
    await asyncio.sleep(1)      # await = JS await
    return {"id": user_id, "name": "张三"}

async def fetch_all():
    # 并发执行（类似 Promise.all）
    results = await asyncio.gather(
        fetch_user(1),
        fetch_user(2),
        fetch_user(3)
    )
    return results

# 运行
results = asyncio.run(fetch_all())
```

### async generator（流式返回）

```python
async def stream_numbers():
    """类似 JS 的 ReadableStream"""
    for i in range(5):
        yield i               # yield = 每次返回一个值
        await asyncio.sleep(0.5)

# 使用
async def main():
    async for num in stream_numbers():
        print(num)

asyncio.run(main())
```

---

## 7. 装饰器（Decorator）

```python
# 装饰器 = JS 的 HOC（高阶函数）
def log_calls(func):
    """记录函数调用"""
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} 返回: {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(1, 2)
# 输出:
# 调用 add
# add 返回: 3
```

### FastAPI 中的装饰器

```python
from fastapi import APIRouter

router = APIRouter()

@router.post("/chat/")           # @decorator
async def chat(request: ChatRequest):
    return {"content": "hello"}
```

相当于 JS 的：
```js
const chat = async (req, res) => { ... }
router.post('/chat/', chat)
```

---

## 8. 上下文管理器

```python
# with 语句 = JS 的 using / try-with-resources
with open("file.txt", "r") as f:
    content = f.read()
# 文件自动关闭

# 类实现上下文管理器
class Database:
    def __enter__(self):
        print("连接数据库")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("关闭数据库")
        return False  # 不抑制异常

with Database() as db:
    print("使用数据库")
```

---

## 9. 模块与导入

```python
# 同一目录下
from src.schema.chat import ChatRequest
from src.service.llm import llm_service
from src import config  # 导入 src/__init__.py

# 相对导入
from .chat import router      # 同级
from ..service.llm import LLM  # 上级

# 导入并起别名
import numpy as np
from fastapi import FastAPI as FA

# 条件导入
try:
    from pydantic import BaseModel
except ImportError:
    from typing import Generic  # 备用
```

---

## 10. 类型注解（Type Hints）

```python
from typing import List, Dict, Optional, Union, Callable

# 基础类型
name: str = "张三"
age: int = 25
scores: list[int] = [90, 85]     # Python 3.9+
scores: List[int] = [90, 85]     # Python 3.9 之前

# 可选类型
nickname: Optional[str] = None    # 可以是 str 或 None
nickname: str | None = None       # Python 3.10+

# 字典
user: Dict[str, Union[str, int]] = {"name": "张三", "age": 25}

# 函数类型
Callback = Callable[[int, str], bool]  # (int, str) -> bool

# 返回类型
def process(data: list[int]) -> dict[str, int]:
    return {"count": len(data), "sum": sum(data)}
```

---

## 11. 常见操作

```python
# 字符串
name = "Fish-RAG"
name.upper()                     # "FISH-RAG"
name.lower()                     # "fish-rag"
name.replace("RAG", "Chat")      # "Fish-Chat"
name.split("-")                  # ["Fish", "RAG"]
f"{name} v2"                    # f-string "Fish-RAG v2"
" ".join(["a", "b", "c"])       # "a b c"

# 列表
fruits = ["apple", "banana"]
fruits.append("orange")          # 添加
fruits.extend(["grape", "melon"])  # 批量添加
fruits.pop()                      # 弹出最后一个
fruits.insert(0, "mango")        # 插入
fruits.sort()                     # 排序
reversed(fruits)                  # 反转（返回迭代器）

# 字典
user = {"name": "张三", "age": 25}
user.keys()                       # dict_keys(['name', 'age'])
user.values()                     # dict_values(['张三', 25])
user.items()                      # dict_items([('name', '张三'), ...])
user.update({"role": "admin"})    # 合并
{**user1, **user2}                # 合并字典

# 解包
a, *rest, b = [1, 2, 3, 4, 5]    # a=1, rest=[2,3,4], b=5
first, second = (1, 2)
```

---

## 12. Pydantic 快速入门

```python
from pydantic import BaseModel, Field
from typing import List, Optional

class Message(BaseModel):
    """类似 JS 的 Zod schema"""
    role: str = Field(..., description="角色")
    content: str = Field(..., description="消息内容")

class ChatRequest(BaseModel):
    """请求模型"""
    messages: List[Message]                    # 必填
    model: str = "gpt-4"                      # 有默认值
    temperature: float = Field(default=0.7, ge=0, le=2)  # 范围限制
    stream: bool = False
    optional_field: Optional[str] = None       # 可选字段

# 自动验证
request = ChatRequest(
    messages=[{"role": "user", "content": "你好"}],
    model="gpt-4",
    temperature: 0.8
)

# 转字典
request.model_dump()          # {"messages": [...], "model": "gpt-4", ...}
request.model_dump_json()     # JSON 字符串
```

---

## 13. FastAPI 关键概念

### 路由
```python
@router.post("/chat/")           # POST /chat/
@router.get("/chat/{chat_id}")   # GET /chat/123
@router.delete("/chat/{chat_id}") # DELETE
```

### 请求获取
```python
from fastapi import Query, Path, Header, Body

@router.get("/items/{item_id}")
async def get_item(
    item_id: int = Path(..., description="物品ID"),  # 路径参数
    q: str = Query(None, description="搜索词"),       # 查询参数
    x_token: str = Header(..., description="Token"), # Header
):
    return {"item_id": item_id, "q": q}
```

### 依赖注入
```python
from fastapi import Depends

async def get_current_user(token: str = Header(...)):
    return {"user_id": 1}

@router.post("/protected")
async def protected_route(user: dict = Depends(get_current_user)):
    return {"data": "secret", "user": user}
```

---

## 14. 项目结构参考

```
fish-Rag/
├── src/
│   ├── __init__.py           # 包入口，可选
│   ├── main.py               # 应用入口
│   ├── config.py             # 配置
│   ├── router/
│   │   ├── __init__.py
│   │   └── chat.py           # 对话路由
│   ├── schema/
│   │   ├── __init__.py
│   │   └── chat.py           # Pydantic 模型
│   ├── service/
│   │   ├── __init__.py
│   │   └── llm.py            # LLM 服务
│   └── model/
│       ├── __init__.py
│       └── conversation.py   # 对话管理
├── tests/
├── docs/                     # 文档
├── .env                      # 环境变量
└── pyproject.toml            # 项目配置
```

---

## 下一步

- 熟悉 Python 语法后，继续学习：
  1. 异步编程深入（asyncio）
  2. 类型注解高级用法
  3. 装饰器深入
  4. 上下文管理器
