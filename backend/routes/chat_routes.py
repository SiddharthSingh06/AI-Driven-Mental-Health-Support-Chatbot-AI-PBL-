"""
Chat routes for the mental health support chatbot API
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
import logging

from models.request_models import ChatRequest, ChatResponse
from services.emotion_service import EmotionService
from services.response_service import ResponseService
from services.ethics_service import EthicsService
from utils.logger import setup_logger

router = APIRouter()
logger = setup_logger(__name__)

# Initialize services
emotion_service = EmotionService()
response_service = ResponseService()
ethics_service = EthicsService()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest) -> ChatResponse:
    """
    Main chat endpoint that processes user input and returns empathetic response
    """
    try:
        logger.info("=" * 80)
        logger.info(f"🚀 NEW CHAT REQUEST: Processing message: '{request.message[:50]}...'")
        logger.info("=" * 80)
        
        # Step 1: Detect emotion from user input
        logger.info("📍 STEP 1: Starting emotion detection...")
        emotion_result = await emotion_service.detect_emotion(request.message)
        logger.info(f"✅ STEP 1 COMPLETE: Detected emotion: {emotion_result.emotion} (confidence: {emotion_result.confidence:.2f})")
        
        # Step 2: Check for crisis situations
        logger.info("📍 STEP 2: Checking for crisis situations...")
        is_crisis = await ethics_service.detect_crisis(request.message)
        logger.info(f"✅ STEP 2 COMPLETE: Crisis detection result: {is_crisis}")
        
        # Step 3: Generate appropriate response
        logger.info("📍 STEP 3: Generating appropriate response...")
        if is_crisis:
            logger.info("⚠️  CRISIS DETECTED: Generating crisis response...")
            bot_response = await response_service.generate_crisis_response(
                request.message, emotion_result.emotion
            )
            support_resources = ethics_service.get_crisis_resources()
        else:
            logger.info("💬 NORMAL CHAT: Generating empathetic response...")
            bot_response = await response_service.generate_empathetic_response(
                request.message, emotion_result
            )
            support_resources = None
        logger.info("✅ STEP 3 COMPLETE: Response generated")
        
        # Step 4: Get ethical disclaimer
        logger.info("📍 STEP 4: Adding ethical disclaimer...")
        disclaimer = ethics_service.get_disclaimer()
        logger.info("✅ STEP 4 COMPLETE: Disclaimer added")
        
        response = ChatResponse(
            response=bot_response,
            emotion_detected=emotion_result,
            is_crisis=is_crisis,
            disclaimer=disclaimer,
            support_resources=support_resources
        )
        
        logger.info("🎉 CHAT PROCESSING COMPLETE: Response ready to send")
        logger.info("=" * 80)
        return response
        
    except Exception as e:
        logger.error(f"❌ CHAT ERROR: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to process chat request")

@router.get("/emotions")
async def get_supported_emotions() -> Dict[str, Any]:
    """Get list of supported emotions and model information"""
    return {
        "supported_emotions": emotion_service.get_supported_emotions(),
        "emotion_model": emotion_service.get_model_info(),
        "response_model": response_service.get_model_info()
    }

@router.get("/disclaimer")
async def get_disclaimer() -> Dict[str, str]:
    """Get ethical disclaimer"""
    return {"disclaimer": ethics_service.get_disclaimer()}