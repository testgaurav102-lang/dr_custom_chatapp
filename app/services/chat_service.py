
from collections import defaultdict
from app.core.llm_client import get_llm_client
import logging

logger = logging.getLogger(__name__)
_MEMORY = defaultdict(list)

class ChatService:
    def chat(self, session_id:str, message:str):
        try:
            if not session_id or not message:
                raise ValueError("Session ID and message are required")
            
            _MEMORY[session_id].append({"role":"user","content":message})

            client = get_llm_client()
            completion = client.chat.completions.create(
                model="datarobot-deployed-llm",
                messages=_MEMORY[session_id],
                max_tokens=1024,
            )

            answer = completion.choices[0].message.content
            if not answer:
                raise ValueError("Received empty response from LLM")
            
            _MEMORY[session_id].append({"role":"assistant","content":answer})

            return {"answer":answer,"history":_MEMORY[session_id]}
        except Exception as e:
            logger.error(f"Error in chat service: {str(e)}")
            raise ValueError(f"Chat failed: {str(e)}")
