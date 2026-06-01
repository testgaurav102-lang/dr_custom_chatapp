from app.graphs.document_graph import build_graph
import logging

logger = logging.getLogger(__name__)


class DocumentAgent:
    def __init__(self):
        self.graph = build_graph()

    def run(self, content: str, task: str) -> str:
        try:
            if not content or len(content.strip()) == 0:
                raise ValueError("No content provided")
            if not task or len(task.strip()) == 0:
                raise ValueError("No task provided")
            
            state = {"content": content, "task": task, "result": ""}
            final_state = self.graph.invoke(state)
            
            result = final_state.get("result")
            if result is None or result == "":
                raise ValueError("Received empty result from graph")
            
            return result
        except Exception as e:
            logger.error(f"Error in DocumentAgent: {str(e)}")
            raise
