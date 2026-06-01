from app.tools.base import BaseTool
from app.core.llm_client import get_llm_client
import logging

logger = logging.getLogger(__name__)


class DocumentAnalyzerTool(BaseTool):
    name = "document_analyzer"

    def run(self, content: str) -> str:
        try:
            if not content or len(content.strip()) == 0:
                return "No content provided to analyze"
            
            client = get_llm_client()
            completion = client.chat.completions.create(
                model="datarobot-deployed-llm",
                messages=[
                    {"role": "user", "content": f"Analyze the following document and provide key insights, main topics, and important points:\n\n{content}"}
                ],
                max_tokens=512,
            )
            
            answer = completion.choices[0].message.content
            if not answer:
                raise ValueError("Received empty response from LLM")
            return answer
        except Exception as e:
            logger.error(f"Error in DocumentAnalyzerTool: {str(e)}")
            raise ValueError(f"Document analysis failed: {str(e)}")
