from app.tools.base import BaseTool
from app.core.llm_client import get_llm_client
import logging

logger = logging.getLogger(__name__)


class SummarizerTool(BaseTool):
    name = "summarizer"

    def run(self, content: str) -> str:
        try:
            if not content or len(content.strip()) == 0:
                return "No content provided to summarize"
            
            client = get_llm_client()
            completion = client.chat.completions.create(
                model="datarobot-deployed-llm",
                messages=[
                    {"role": "user", "content": f"Summarize the following text in 2-3 sentences:\n\n{content}"}
                ],
                max_tokens=512,
            )
            
            answer = completion.choices[0].message.content
            if not answer:
                raise ValueError("Received empty response from LLM")
            return answer
        except Exception as e:
            logger.error(f"Error in SummarizerTool: {str(e)}")
            raise ValueError(f"Summarization failed: {str(e)}")
