from dotenv import load_dotenv
import os
from openai import OpenAI
from app.core.config import settings
import logging

load_dotenv()
logger = logging.getLogger(__name__)


def get_llm_client() -> OpenAI:
    """
    Initialize and return OpenAI client configured for DataRobot API.
    
    Returns:
        OpenAI: Configured client with DataRobot base URL and API token
        
    Raises:
        ValueError: If required environment variables are not set
    """
    # Get from settings first, then fall back to env vars
    chat_url = settings.CHAT_API_URL or os.getenv("CHAT_API_URL")
    api_token = settings.DATAROBOT_API_TOKEN or os.getenv("DATAROBOT_API_TOKEN")
    
    if not chat_url:
        raise ValueError("CHAT_API_URL environment variable is not set")
    if not api_token:
        raise ValueError("DATAROBOT_API_TOKEN environment variable is not set")
    
    # Clean up URL if it has quotes or spaces
    chat_url = chat_url.strip().strip("'\"")
    
    logger.info(f"Initializing LLM client with base_url: {chat_url}")
    logger.debug(f"API token prefix: {api_token[:20]}..." if len(api_token) > 20 else "API token set")
    
    try:
        client = OpenAI(
            base_url=chat_url,
            api_key=api_token,
            _strict_response_validation=False
        )
        logger.info("LLM client initialized successfully")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize LLM client: {str(e)}")
        raise
