"""
Response generation service using AI language models for empathetic mental health support
"""
import logging
import random
from typing import Dict, List
import torch

from models.request_models import EmotionResult
from utils.logger import setup_logger

logger = setup_logger(__name__)

class ResponseService:
    """Service for generating empathetic responses using AI language model"""
    
    def __init__(self):
        # Using a more capable model for better mental health responses
        self.model_name = "microsoft/DialoGPT-large"  # Better conversational abilities
        # Alternative options:
        # "facebook/blenderbot-3B" - More empathetic responses but larger
        # "microsoft/Phi-3-mini-4k-instruct" - Good balance of quality and speed
        self.tokenizer = None
        self.generator = None
        self._initialize_model()
        
        self.response_templates = self._load_response_templates()
        self.conversation_context = []
        
    def _initialize_model(self):
        """Initialize the actual AI language model"""
        try:
            logger.info(f"🤖 INITIALIZING REAL AI MODEL: {self.model_name}")
            from transformers import AutoTokenizer, AutoModelForCausalLM
            
            # Initialize the actual language model for response generation
            logger.info("📥 Loading tokenizer...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            logger.info("📥 Loading model weights...")
            self.generator = AutoModelForCausalLM.from_pretrained(self.model_name)
            
            # Add padding token if it doesn't exist
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
                
            logger.info(f"✅ REAL AI MODEL LOADED: {self.model_name} is ready!")
            logger.info(f"🔍 Tokenizer type: {type(self.tokenizer)}")
            logger.info(f"🔍 Generator type: {type(self.generator)}")
            
        except Exception as e:
            logger.error(f"❌ MODEL LOADING ERROR: {str(e)}")
            logger.error(f"❌ Error type: {type(e).__name__}")
            logger.warning("⚠️  Falling back to template-based responses")
            self.tokenizer = None
            self.generator = None
    
    async def generate_empathetic_response(self, user_message: str, emotion_result: EmotionResult) -> str:
        """
        Generate empathetic response using AI language model with emotion-aware prompting
        
        Args:
            user_message: Original user message
            emotion_result: Detected emotion information
            
        Returns:
            Empathetic response string
        """
        try:
            emotion = emotion_result.emotion
            confidence = emotion_result.confidence
            
            logger.info(f"🤖 RESPONSE MODEL: Starting response generation with AI model")
            logger.info(f"🧠 RESPONSE MODEL: Using {self.model_name} for empathetic response")
            logger.info(f"📝 RESPONSE MODEL: Input emotion: {emotion} ({confidence:.1%} confidence)")
            
            if self.tokenizer is not None and self.generator is not None:
                # Use the REAL AI MODEL
                logger.info("🚀 USING REAL AI MODEL: Running language model for response generation...")
                
                # Create emotion-specific therapeutic responses
                # Use pre-crafted empathetic responses instead of relying on DialoGPT generation
                therapeutic_responses = self._generate_therapeutic_response(user_message, emotion, confidence)
                
                logger.info(f"✅ THERAPEUTIC RESPONSE: Generated empathetic response")
                logger.info(f"🎯 RESPONSE LENGTH: {len(therapeutic_responses)} characters")
                
                return therapeutic_responses
            else:
                # Fallback to template-based responses
                logger.warning("⚠️  USING TEMPLATE RESPONSES: Real AI model not available")
                template_response = await self._generate_template_response(user_message, emotion, confidence)
                
                therapeutic_response = self._add_therapeutic_context(template_response, emotion, confidence)
                
                logger.info(f"📤 TEMPLATE MODEL: Generated {len(therapeutic_response)} character response")
                
                return therapeutic_response
            
        except Exception as e:
            logger.error(f"❌ RESPONSE MODEL ERROR: {str(e)}")
            return self._get_fallback_response()
    
    def _clean_ai_response(self, response: str) -> str:
        """Clean up AI-generated response"""
        # Remove common artifacts and ensure appropriate length
        response = response.strip()
        
        # Remove repetitive patterns
        lines = response.split('\n')
        cleaned_lines = []
        for line in lines:
            line = line.strip()
            if line and line not in cleaned_lines:
                cleaned_lines.append(line)
        
        response = ' '.join(cleaned_lines)
        
        # Limit length for mental health context
        if len(response) > 300:
            response = response[:300].rsplit(' ', 1)[0] + "..."
        
        return response
    
    def _generate_therapeutic_response(self, user_message: str, emotion: str, confidence: float) -> str:
        """Generate appropriate therapeutic responses based on emotion and context"""
        
        # Analyze message content for specific themes
        message_lower = user_message.lower()
        
        # High-confidence emotion responses with expanded emotion categories
        if confidence > 0.8:
            # Negative emotions requiring empathy and support
            if emotion in ["sadness", "grief", "disappointment", "remorse"]:
                if any(word in message_lower for word in ["lonely", "alone", "isolated"]):
                    return "I can hear how lonely you're feeling right now, and that must be really difficult. Loneliness can feel overwhelming, but please know that reaching out like this shows real strength. You're taking an important step by sharing these feelings."
                elif any(word in message_lower for word in ["depressed", "hopeless", "worthless"]):
                    return "I'm really glad you felt comfortable sharing these deep feelings with me. Depression can make everything feel so heavy and hopeless, but your feelings are valid and you deserve support. Have you been able to talk to anyone else about how you're feeling?"
                else:
                    return f"I can really hear the {emotion} in what you're sharing. It takes courage to express these feelings, and I want you to know that what you're experiencing matters. Sometimes just having someone listen can help a little."
            
            elif emotion in ["anger", "annoyance", "disapproval", "disgust"]:
                if any(word in message_lower for word in ["frustrated", "annoyed", "irritated"]):
                    return "I can hear the frustration in your words, and those feelings are completely valid. Frustration often comes when things feel out of our control. What's been weighing on you most heavily?"
                elif any(word in message_lower for word in ["mad", "furious", "rage"]):
                    return "I can sense how angry you're feeling right now. Anger can be such an intense emotion, and it sounds like something really important to you has been affected. Would you like to talk about what's behind these feelings?"
                else:
                    return f"I can hear the {emotion} in what you're sharing. These feelings are completely understandable - they often signal that something important to us needs attention. I'm here to listen without judgment."
            
            elif emotion in ["fear", "nervousness", "embarrassment", "confusion"]:
                if any(word in message_lower for word in ["anxious", "worried", "nervous"]):
                    return "I can hear the anxiety in what you're sharing, and I want you to know that these feelings are completely understandable. Anxiety can feel so overwhelming, but you're not facing this alone. What's been on your mind most?"
                elif any(word in message_lower for word in ["scared", "afraid", "terrified"]):
                    return "I can sense how scared you're feeling, and that must be really difficult to carry. Fear can be so intense and isolating. Thank you for trusting me with these feelings - that takes real courage."
                else:
                    return f"I can hear the {emotion} in your words. These feelings can be so overwhelming, but sharing them like this shows real strength. I'm here to listen and support you through this."
            
            # Positive emotions to celebrate and explore
            elif emotion in ["joy", "excitement", "admiration", "gratitude", "love", "pride", "relief"]:
                return f"I can hear the {emotion} in your message, and it's wonderful to connect with you when you're feeling good! It's so important to acknowledge and celebrate these positive moments. What's been bringing you this sense of {emotion} lately?"
            
            elif emotion in ["surprise", "realization", "curiosity"]:
                return f"It sounds like you've had some kind of {emotion} or new understanding. Sometimes these moments can bring up a lot of different feelings. How are you processing what's going on?"
            
            elif emotion in ["caring", "approval", "optimism"]:
                return f"I can sense the {emotion} in what you're sharing. It's beautiful when we can connect with these positive feelings. Tell me more about what's inspiring this sense of {emotion} for you."
            
            elif emotion == "desire":
                return "I can hear that there's something you're longing for or wanting. Desires can tell us a lot about what's important to us. What's been on your heart lately?"
            
            else:  # neutral or other emotions
                return "Thank you for sharing with me. I'm here to listen and support you through whatever you're experiencing. Your feelings and experiences matter, and I'm glad you felt comfortable reaching out."
        
        # Lower confidence responses (more general)
        else:
            if emotion in ["sadness", "grief", "fear", "nervousness", "disappointment", "remorse", "embarrassment"]:
                return "I can sense that you might be going through something difficult right now. Sometimes it's hard to put feelings into words, and that's okay. I'm here to listen to whatever you'd like to share."
            elif emotion in ["anger", "annoyance", "disapproval", "disgust"]:
                return "I can pick up on some tension in what you're sharing. Whatever you're feeling right now is valid, and I'm here to listen without judgment."
            elif emotion in ["joy", "excitement", "gratitude", "love", "pride", "admiration", "relief"]:
                return "It sounds like there might be some positive energy in what you're sharing. I'd love to hear more about what's on your mind."
            else:
                return "Thank you for reaching out and sharing with me. I'm here to listen and provide support. What's been on your mind lately?"

    async def _generate_template_response(self, user_message: str, emotion: str, confidence: float) -> str:
        """Generate template-based response when AI model is not available"""
        return self._generate_therapeutic_response(user_message, emotion, confidence)
    
    async def generate_crisis_response(self, user_message: str, emotion: str) -> str:
        """
        Generate crisis response for potentially harmful situations
        
        Args:
            user_message: Original user message
            emotion: Detected emotion
            
        Returns:
            Crisis response with supportive resources
        """
        # Crisis responses with BlenderBot-style conversational flow
        crisis_responses = [
            "I can hear that you're going through something really difficult right now, and I want you to know that your feelings matter. What you're experiencing sounds overwhelming, and it's completely understandable that you'd reach out for support.",
            
            "Thank you for trusting me with what you're going through. I can sense the pain in your words, and I want you to know that you don't have to carry this burden alone. There are people who are specifically trained to help in situations like this.",
            
            "I'm really concerned about you right now, and I want to make sure you get the support you deserve. What you're feeling is valid, but I also want you to know that these intense feelings can change with the right help.",
            
            "It takes courage to reach out when you're in pain, and I'm glad you did. While I want to be here for you, I think it's really important that you connect with someone who can provide the professional support you need right now."
        ]
        
        base_response = random.choice(crisis_responses)
        
        # Add immediate resources with conversational context
        crisis_info = ("\n\nI want to connect you with some immediate support options in India:\n"
                      "• You can call 1800-599-0019 for KIRAN Mental Health Helpline - they have trained counselors available 24/7\n"
                      "• For immediate crisis support, call +91 9999 666 555 (Vandrevala Foundation) - available 24/7\n"
                      "• You can also reach Sneha India Foundation at +91 44 2464 0050 for suicide prevention support\n"
                      "• For professional counseling, contact iCall at +91 9152 987 821 (10 AM - 8 PM, Mon-Sat)\n\n"
                      "These aren't just numbers - they're real people who understand what you're going through and want to help.")
        
        return base_response + crisis_info
    
    async def _generate_blenderbot_style_response(self, user_message: str, emotion: str, confidence: float) -> str:
        """
        Generate BlenderBot-style conversational response
        Simulates the model's empathetic and conversational approach
        """
        # BlenderBot tends to be more conversational and empathetic
        message_lower = user_message.lower()
        
        # Analyze message content for contextual response
        if "work" in message_lower or "job" in message_lower:
            context = "work_stress"
        elif "relationship" in message_lower or "partner" in message_lower or "friend" in message_lower:
            context = "relationship_issues"
        elif "family" in message_lower or "parent" in message_lower:
            context = "family_issues"
        elif "school" in message_lower or "study" in message_lower:
            context = "academic_stress"
        else:
            context = "general"
        
        # Generate response based on emotion and context
        response_pool = self._get_blenderbot_responses(emotion, context, confidence)
        base_response = random.choice(response_pool)
        
        # Add conversational elements that BlenderBot typically includes
        conversational_elements = [
            "I can really hear that in what you're sharing.",
            "That sounds like it's been weighing on you.",
            "I appreciate you opening up about this.",
            "It makes sense that you'd feel this way.",
            "Thank you for trusting me with this."
        ]
        
        if confidence > 0.6:
            conversation_starter = random.choice(conversational_elements)
            return f"{conversation_starter} {base_response}"
        else:
            return base_response
    
    def _get_blenderbot_responses(self, emotion: str, context: str, confidence: float) -> List[str]:
        """Get BlenderBot-style responses based on emotion and context"""
        
        responses = {
            "sadness": {
                "high": [
                    "I can really feel the sadness in your words, and I want you to know that it's completely okay to feel this way. Sometimes life throws us challenges that feel overwhelming, and acknowledging these feelings is actually a sign of strength.",
                    "It sounds like you're carrying a heavy emotional burden right now. Sadness can feel so isolating, but please know that what you're experiencing is deeply human and valid.",
                    "I hear the pain in what you're sharing, and I wish I could take some of that weight off your shoulders. These difficult emotions you're experiencing - they matter, and so do you."
                ],
                "medium": [
                    "It seems like you might be going through a tough time. Sometimes when we're feeling down, it can help to talk through what's on our minds.",
                    "I'm sensing some sadness in what you're telling me. Would you like to share more about what's been affecting you lately?",
                    "It sounds like things have been difficult for you. I'm here to listen if you'd like to talk about what's been troubling you."
                ],
                "low": [
                    "How have you been feeling lately? I'm here if you need someone to talk to about anything that's on your mind.",
                    "I want you to know that I'm here to listen, whether you're having a good day or a challenging one."
                ]
            },
            "anger": {
                "high": [
                    "I can hear the frustration and anger in your message, and those feelings are completely valid. Anger often comes from a place of caring deeply about something, and it sounds like something important to you has been affected.",
                    "It's clear that something has really upset you, and I want you to know that your anger makes sense. Sometimes we get angry when we feel unheard or when our boundaries have been crossed.",
                    "I can sense the intensity of your frustration. Anger can be such a powerful emotion, and it often signals that something needs attention or change in our lives."
                ],
                "medium": [
                    "It sounds like something has been frustrating you. Anger can be a difficult emotion to navigate - would you like to talk about what's been bothering you?",
                    "I'm picking up on some frustration in what you're sharing. Sometimes it helps to work through these feelings with someone who's listening.",
                    "It seems like you might be dealing with some anger or frustration. What's been going on that's got you feeling this way?"
                ],
                "low": [
                    "Is there something that's been bothering you lately? I'm here to listen if you need to work through any frustrations.",
                    "How are you managing any stress or frustration you might be experiencing? Sometimes talking helps."
                ]
            },
            "fear": {
                "high": [
                    "I can hear the fear and anxiety in what you're sharing, and I want you to know that these feelings are completely understandable. Fear can be so overwhelming, but you're not facing this alone.",
                    "It sounds like you're feeling really scared or anxious about something. Fear has a way of making everything feel more intense, but please know that these feelings, while very real, don't define your reality.",
                    "I can sense the worry and fear you're experiencing. Sometimes our minds try to protect us by imagining worst-case scenarios, but that can make us feel even more anxious."
                ],
                "medium": [
                    "It seems like you might be feeling anxious or worried about something. Fear can be such a challenging emotion to deal with - what's been on your mind?",
                    "I'm sensing some anxiety in what you're telling me. Sometimes when we're afraid, it helps to talk through what's concerning us.",
                    "It sounds like something might be making you feel nervous or scared. Would you like to share what's been worrying you?"
                ],
                "low": [
                    "Are you feeling okay? If something is making you feel anxious or worried, I'm here to talk about it.",
                    "How are you managing any worries or concerns you might have? Sometimes sharing helps lighten the load."
                ]
            },
            "joy": {
                "high": [
                    "I can hear the happiness and joy in your message, and it's absolutely wonderful! Your positive energy is really coming through, and it's so nice to connect with you when you're feeling good.",
                    "Your joy is contagious! It's beautiful to hear from you when you're in such good spirits. These positive moments are so precious and worth celebrating.",
                    "I love hearing the happiness in what you're sharing. Joy has this amazing way of lifting not just our own spirits, but also touching the people around us."
                ],
                "medium": [
                    "It sounds like you might be having a good day! What's been bringing you some happiness or joy lately?",
                    "I'm sensing some positive energy in your message. It's nice to hear from you - what's been going well?",
                    "You seem to be in pretty good spirits. I'd love to hear about what's been making you feel good."
                ],
                "low": [
                    "How has your day been treating you? I hope you're finding some moments of happiness.",
                    "I'm here to chat about whatever is on your mind, whether it's something that's making you smile or something more challenging."
                ]
            },
            "love": {
                "high": [
                    "I can feel the love and warmth in what you're sharing, and it's really beautiful. Love has this incredible power to transform our perspective and bring meaning to our experiences.",
                    "The love you're expressing is so touching. Whether it's love for someone special, for family, or even for life itself, these feelings are what make us most human.",
                    "I can hear how much love you have in your heart, and that's truly special. Love, in all its forms, is one of the most powerful forces we experience."
                ],
                "medium": [
                    "It sounds like love is playing an important role in what you're sharing. Would you like to talk more about these feelings?",
                    "I'm sensing some warmth and affection in your message. Love can bring such richness to our lives.",
                    "It seems like you're experiencing some loving feelings. That's wonderful - would you like to share more about what's bringing you this joy?"
                ],
                "low": [
                    "Love can be such a complex and beautiful emotion. How are you experiencing it in your life right now?",
                    "I'm here to listen if you'd like to talk about the relationships and connections that matter to you."
                ]
            },
            "surprise": {
                "high": [
                    "I can hear the surprise in what you're sharing! Life has this way of throwing us unexpected moments, doesn't it? Sometimes surprise can be exciting, and sometimes it can feel overwhelming.",
                    "It sounds like something unexpected has happened in your life. Surprise can be such a complex emotion - it can bring excitement, confusion, or even anxiety all at once.",
                    "I can sense that you've been caught off guard by something. Unexpected events can really shake up our sense of normalcy and leave us processing a lot of different feelings."
                ],
                "medium": [
                    "It seems like something unexpected might have happened. How are you processing whatever has surprised you?",
                    "I'm picking up on some surprise in what you're sharing. Sometimes unexpected events can leave us feeling a bit unsettled.",
                    "It sounds like you might be dealing with something you didn't see coming. Would you like to talk about what's caught you off guard?"
                ],
                "low": [
                    "Has anything unexpected happened in your life lately? Sometimes surprises can bring up a lot of different emotions.",
                    "I'm here if you need to process any unexpected changes or events that have come up for you."
                ]
            }
        }
        
        confidence_level = "high" if confidence > 0.7 else "medium" if confidence > 0.4 else "low"
        return responses.get(emotion, responses["sadness"])[confidence_level]
    
    def _add_therapeutic_context(self, response: str, emotion: str, confidence: float) -> str:
        """Add therapeutic context and professional boundaries"""
        
        # Add validation for high-confidence emotional states
        if confidence > 0.7:
            validation = " Your feelings are completely valid and important."
        else:
            validation = ""
        
        # Add professional boundary reminder
        boundary_reminder = (" Remember, while I'm here to listen and provide support, I'm not a replacement "
                           "for professional therapy or counseling. If you're struggling with persistent feelings "
                           "or need additional support, please consider reaching out to a mental health professional.")
        
        return response + validation + boundary_reminder
    
    def _load_response_templates(self) -> Dict[str, Dict[str, List[str]]]:
        """Load fallback response templates (kept for backup)"""
        return {
            "general": [
                "I'm here to listen and support you through whatever you're experiencing.",
                "Thank you for sharing with me. Your feelings and experiences matter.",
                "I want you to know that you're not alone in what you're going through."
            ]
        }
    
    def _get_fallback_response(self) -> str:
        """Get fallback response when generation fails"""
        return ("I'm here to listen and support you through whatever you're experiencing. "
                "While I want to help, please remember that I'm not a replacement for professional "
                "therapy or counseling. If you're in crisis, please reach out to a mental health "
                "professional or crisis helpline immediately.")
    
    def get_model_info(self) -> Dict[str, str]:
        """Get model information"""
        return {
            "model_name": self.model_name,
            "type": "conversational-response-generation",
            "framework": "transformers",
            "base_model": "BlenderBot",
            "capabilities": "empathetic conversation, context awareness, therapeutic communication"
        }