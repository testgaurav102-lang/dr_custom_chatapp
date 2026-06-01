from app.agents.document_agent import DocumentAgent


class DocumentService:
    def __init__(self):
        self.agent = DocumentAgent()

    def process(self, content: str, task: str) -> str:
        return self.agent.run(content, task)
