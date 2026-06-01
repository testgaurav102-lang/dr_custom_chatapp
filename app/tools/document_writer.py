from app.tools.base import BaseTool
from app.core.llm_client import get_llm_client
import logging

logger = logging.getLogger(__name__)


class DocumentWriterTool(BaseTool):
    name = "document_writer"

    def run(self, content: str) -> str:
        try:
            if not content or len(content.strip()) == 0:
                return "# Generated Documentation\n\nNo content provided"
            
            client = get_llm_client()
            completion = client.chat.completions.create(
                model="datarobot-deployed-llm",
                messages=[
                    {"role": "user", "content": f"Generate comprehensive Markdown documentation from the following content. Include sections for Overview, Key Points, and Technical Details:\n\n{content}"}
                ],
                max_tokens=512,
            )
            
            answer = completion.choices[0].message.content
            if not answer:
                raise ValueError("Received empty response from LLM")
            return answer
        except Exception as e:
            logger.error(f"Error in DocumentWriterTool: {str(e)}")
            raise ValueError(f"Documentation generation failed: {str(e)}")
