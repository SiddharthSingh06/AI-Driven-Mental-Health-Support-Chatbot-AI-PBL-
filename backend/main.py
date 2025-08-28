"""
Main FastAPI application entry point for Mental Health Support Chatbot
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import logging
import sys
import os
from typing import Dict, Any

from routes.chat_routes import router as chat_router
from utils.logger import setup_logger

# Configure verbose logging to see all AI model actions
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Setup logging
logger = setup_logger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Mental Health Support Chatbot",
    description="AI-driven empathetic mental health support with emotion recognition",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat_router, prefix="/api/v1", tags=["chat"])

@app.get("/")
async def root() -> Dict[str, str]:
    """Root endpoint with API information"""
    return {
        "message": "Mental Health Support Chatbot API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "active"
    }

@app.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {"status": "healthy", "service": "mental-health-chatbot"}

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled errors"""
    logger.error(f"Unhandled error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "message": "Something went wrong"}
    )

if __name__ == "__main__":
    print("🚀 Starting Mental Health Support Chatbot API...")
    print("🤖 AI Models: BERT (emotion detection) + Therapeutic Response Generation")
    print("🔍 Verbose Logging: ENABLED - You'll see all AI model actions!")
    print("📝 API Documentation: http://localhost:8000/docs")
    print("🔄 Health check: http://localhost:8000/health")
    print("💬 Chat endpoint: POST http://localhost:8000/api/v1/chat")
    print("🛑 Press Ctrl+C to stop the server")
    print("\n" + "="*80)
    print("AI MODEL ACTIONS WILL APPEAR BELOW:")
    print("="*80)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug"
    )