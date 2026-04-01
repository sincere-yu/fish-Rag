"""文档解析器，支持 PDF/DOCX/TXT/MD 格式"""
from abc import ABC, abstractmethod
from pathlib import Path
import fitz  # pymupdf
from docx import Document


class BaseParser(ABC):
    @abstractmethod
    def parse(self, file_path: str) -> str:
        """返回纯文本内容"""
        pass


class PdfParser(BaseParser):
    def parse(self, file_path: str) -> str:
        text_parts = []
        with fitz.open(file_path) as doc:
            for page in doc:
                text_parts.append(page.get_text())
        return "\n".join(text_parts)


class DocxParser(BaseParser):
    def parse(self, file_path: str) -> str:
        doc = Document(file_path)
        return "\n".join(p.text for p in doc.paragraphs)


class TxtParser(BaseParser):
    def parse(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


class MdParser(BaseParser):
    """简单 Markdown 解析器，去掉代码块和标题标记，保留正文"""
    def parse(self, file_path: str) -> str:
        content = Path(file_path).read_text(encoding="utf-8")
        lines = content.splitlines()
        result = []
        in_code = False
        for line in lines:
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if not in_code:
                result.append(line.lstrip("#*>-").strip())
        return "\n".join(result)


class DocumentParser:
    """文档解析工厂，根据扩展名选择解析器"""
    _parsers = {
        ".pdf": PdfParser,
        ".docx": DocxParser,
        ".txt": TxtParser,
        ".md": MdParser,
    }

    @classmethod
    def parse(cls, file_path: str) -> str:
        ext = Path(file_path).suffix.lower()
        if ext not in cls._parsers:
            raise ValueError(f"不支持的文档格式: {ext}")
        parser = cls._parsers[ext]()
        return parser.parse(file_path)
