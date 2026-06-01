
from fastapi import APIRouter, HTTPException
import logging
from app.models.schemas import (
    DocumentRequest, DocumentResponse,
    ChatRequest, ChatResponse, ChatMessage
)
from app.services.document_service import DocumentService
from app.services.chat_service import ChatService

router = APIRouter()
service = DocumentService()
chat_service = ChatService()
logger = logging.getLogger(__name__)

@router.post("/documents/process", response_model=DocumentResponse)
def process_document(request: DocumentRequest):
    try:
        result = service.process(request.content, request.task)
        if result is None or result == "":
            raise ValueError("Received empty result from service")
        return DocumentResponse(task=request.task, result=result)
    except Exception as e:
        logger.error(f"Error processing document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        logger.info(f"Chat request: session_id={request.session_id}, message={request.message}")
        
        if not request.session_id or not request.message:
            raise ValueError("session_id and message are required")
        
        result = chat_service.chat(request.session_id, request.message)
        
        if result is None or "answer" not in result:
            raise ValueError("Received invalid result from chat service")
        
        # Ensure history is a list of ChatMessage objects
        history = []
        for msg in result.get("history", []):
            if isinstance(msg, dict):
                history.append(ChatMessage(**msg))
            else:
                history.append(msg)
        
        response = ChatResponse(answer=result["answer"], history=history)
        logger.info(f"Chat response: {response}")
        return response
    except ValueError as e:
        logger.error(f"Validation error in chat: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error in chat: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error in chat: {str(e)}")
