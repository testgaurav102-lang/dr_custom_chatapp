from app.tools.base import BaseTool


class DocumentReaderTool(BaseTool):
    name = "document_reader"

    def run(self, content: str) -> str:
        return content.strip()
