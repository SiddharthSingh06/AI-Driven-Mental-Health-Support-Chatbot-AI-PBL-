"""
Emotion detection service using Hugging Face transformers
"""
import logging
from typing import Dict, List
import asyncio

from models.request_models import EmotionResult
from utils.logger import setup_logger

logger = setup_logger(__name__)

class EmotionService:
    """Service for detecting emotions in user text using BERT-based model"""
    
    def __init__(self):
        # Using a more comprehensive emotion model with better mental health coverage
        self.model_name = "SamLowe/roberta-base-go_emotions"
        self.supported_emotions = [
            "admiration", "amusement", "anger", "annoyance", "approval", "caring", 
            "confusion", "curiosity", "desire", "disappointment", "disapproval", 
            "disgust", "embarrassment", "excitement", "fear", "gratitude", "grief", 
            "joy", "love", "nervousness", "optimism", "pride", "realization", 
            "relief", "remorse", "sadness", "surprise", "neutral"
        ]
        self.classifier = None
        self._initialize_model()
        
    def _initialize_model(self):
        """Initialize the actual BERT emotion classification model"""
        try:
            logger.info(f"🤖 INITIALIZING REAL AI MODEL: {self.model_name}")
            from transformers import pipeline
            
            # Initialize the actual BERT model for emotion classification
            logger.info("📥 Downloading/loading model weights...")
            self.classifier = pipeline(
                "text-classification", 
                model=self.model_name,
                top_k=None  # Return all scores
            )
            logger.info(f"✅ REAL AI MODEL LOADED: {self.model_name} is ready!")
            logger.info(f"🔍 Model type: {type(self.classifier)}")
            
        except Exception as e:
            logger.error(f"❌ MODEL LOADING ERROR: {str(e)}")
            logger.error(f"❌ Error type: {type(e).__name__}")
            logger.warning("⚠️  Falling back to mock implementation")
            self.classifier = None
    
    async def detect_emotion(self, text: str) -> EmotionResult:
        """
        Detect emotion from text using BERT-based transformer model
        
        Args:
            text: Input text to analyze
            
        Returns:
            EmotionResult with detected emotion and confidence scores
        """
        try:
            logger.info(f"🤖 EMOTION MODEL: Starting emotion analysis for text: '{text[:100]}...'")
            logger.info(f"🧠 EMOTION MODEL: Using {self.model_name} for emotion classification")
            
            if self.classifier is not None:
                # Use the REAL AI MODEL
                logger.info("🚀 USING REAL AI MODEL: Running BERT emotion classification...")
                
                # Run the actual BERT model
                results = self.classifier(text)
                
                # Convert results to our format
                emotion_scores = {}
                for result in results[0]:  # results is a list with one element
                    emotion_scores[result['label'].lower()] = result['score']
                
                # Find primary emotion
                primary_emotion = max(emotion_scores, key=emotion_scores.get)
                confidence = emotion_scores[primary_emotion]
                
                logger.info(f"✅ REAL AI MODEL: BERT analysis complete!")
                logger.info(f"📊 REAL AI MODEL: Primary emotion detected: {primary_emotion} ({confidence:.1%} confidence)")
                logger.info(f"📈 REAL AI MODEL: All emotion scores: {dict(sorted(emotion_scores.items(), key=lambda x: x[1], reverse=True))}")
                
                return EmotionResult(
                    emotion=primary_emotion,
                    confidence=confidence,
                    all_emotions=emotion_scores
                )
            else:
                # Fallback to mock if model failed to load
                logger.warning("⚠️  USING MOCK MODEL: Real AI model not available")
                mock_results = await self._enhanced_emotion_detection(text)
                
                primary_emotion = max(mock_results, key=mock_results.get)
                confidence = mock_results[primary_emotion]
                
                logger.info(f"📊 MOCK MODEL: Primary emotion detected: {primary_emotion} ({confidence:.1%} confidence)")
                
                return EmotionResult(
                    emotion=primary_emotion,
                    confidence=confidence,
                    all_emotions=mock_results
                )
            
        except Exception as e:
            logger.error(f"❌ EMOTION MODEL ERROR: {str(e)}")
            # Fallback to neutral emotion
            return EmotionResult(
                emotion="sadness",
                confidence=0.5,
                all_emotions={"sadness": 0.5}
            )
    
    async def _enhanced_emotion_detection(self, text: str) -> Dict[str, float]:
        """
        Enhanced emotion detection logic simulating BERT-based model
        In production, replace with actual model inference
        """
        text_lower = text.lower()
        
        # Initialize emotion scores
        emotions = {emotion: 0.0 for emotion in self.supported_emotions}
        
        # Sadness indicators
        sadness_words = ["sad", "depressed", "down", "unhappy", "hopeless", "lonely", "empty", 
                        "worthless", "despair", "grief", "sorrow", "miserable", "devastated"]
        sadness_score = sum(0.15 for word in sadness_words if word in text_lower)
        emotions["sadness"] = min(sadness_score, 0.9)
        
        # Joy indicators
        joy_words = ["happy", "joy", "excited", "great", "wonderful", "amazing", "fantastic", 
                    "thrilled", "delighted", "cheerful", "elated", "euphoric", "blissful"]
        joy_score = sum(0.15 for word in joy_words if word in text_lower)
        emotions["joy"] = min(joy_score, 0.9)
        
        # Love indicators
        love_words = ["love", "adore", "cherish", "treasure", "affection", "care", "devoted", 
                     "passionate", "romantic", "heart", "beloved", "darling"]
        love_score = sum(0.15 for word in love_words if word in text_lower)
        emotions["love"] = min(love_score, 0.9)
        
        # Anger indicators
        anger_words = ["angry", "mad", "frustrated", "annoyed", "furious", "rage", "irritated", 
                      "outraged", "livid", "enraged", "hostile", "resentful", "bitter"]
        anger_score = sum(0.15 for word in anger_words if word in text_lower)
        emotions["anger"] = min(anger_score, 0.9)
        
        # Fear indicators
        fear_words = ["scared", "afraid", "worried", "anxious", "panic", "terrified", "nervous", 
                     "frightened", "alarmed", "concerned", "apprehensive", "dread", "phobia"]
        fear_score = sum(0.15 for word in fear_words if word in text_lower)
        emotions["fear"] = min(fear_score, 0.9)
        
        # Surprise indicators
        surprise_words = ["surprised", "shocked", "amazed", "astonished", "stunned", "bewildered", 
                         "confused", "unexpected", "sudden", "startled", "flabbergasted"]
        surprise_score = sum(0.15 for word in surprise_words if word in text_lower)
        emotions["surprise"] = min(surprise_score, 0.9)
        
        # Crisis-related content typically maps to sadness and fear
        crisis_words = ["kill", "suicide", "die", "end it all", "hurt myself", "self harm", "overdose"]
        if any(word in text_lower for word in crisis_words):
            emotions["sadness"] = max(emotions["sadness"], 0.8)
            emotions["fear"] = max(emotions["fear"], 0.6)
        
        # Normalize scores to ensure they sum to 1.0
        total_score = sum(emotions.values())
        if total_score == 0:
            # Default to sadness if no emotions detected (common in mental health context)
            emotions["sadness"] = 0.6
            emotions["fear"] = 0.2
            emotions["joy"] = 0.1
            emotions["anger"] = 0.05
            emotions["love"] = 0.03
            emotions["surprise"] = 0.02
        else:
            # Normalize existing scores
            for emotion in emotions:
                emotions[emotion] = emotions[emotion] / total_score
        
        return emotions
    
    def get_supported_emotions(self) -> List[str]:
        """Get list of supported emotions"""
        return self.supported_emotions
    
    def get_model_info(self) -> Dict[str, str]:
        """Get model information"""
        return {
            "model_name": self.model_name,
            "type": "emotion-classification",
            "framework": "transformers",
            "base_model": "BERT",
            "emotions": ", ".join(self.supported_emotions)
        }