from app.tools.document_reader import DocumentReaderTool
from app.tools.document_analyzer import DocumentAnalyzerTool
from app.tools.summarizer import SummarizerTool
from app.tools.document_writer import DocumentWriterTool


class MCPToolRegistry:
    '''
    Simple MCP-style registry.
    Tools are registered and invoked by name.
    '''

    def __init__(self):
        self.tools = {
            "read": DocumentReaderTool(),
            "analyze": DocumentAnalyzerTool(),
            "summarize": SummarizerTool(),
            "write_docs": DocumentWriterTool(),
        }

    def get(self, name: str):
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")
        return self.tools[name]
