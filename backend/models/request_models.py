"""
Pydantic models for API requests and responses
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str = Field(..., min_length=1, max_length=1000, description="User message")
    user_id: Optional[str] = Field(default=None, description="Optional user identifier")
    context: Optional[Dict[str, Any]] = Field(default={}, description="Additional context")

class EmotionResult(BaseModel):
    """Model for emotion detection results"""
    emotion: str = Field(..., description="Primary detected emotion")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    all_emotions: Dict[str, float] = Field(..., description="All emotion scores")

class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    response: str = Field(..., description="Bot response message")
    emotion_detected: EmotionResult = Field(..., description="Detected emotion information")
    is_crisis: bool = Field(..., description="Whether crisis was detected")
    disclaimer: str = Field(..., description="Ethical disclaimer")
    timestamp: datetime = Field(default_factory=datetime.now)
    support_resources: Optional[List[str]] = Field(default=None, description="Crisis support resources")

class HealthResponse(BaseModel):
    """Health check response model"""
    status: str
    service: str
    timestamp: datetime = Field(default_factory=datetime.now)