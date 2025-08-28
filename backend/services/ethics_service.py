"""
Ethics and crisis detection service for mental health support chatbot
"""
import logging
import re
from typing import List, Dict, Any

from utils.logger import setup_logger

logger = setup_logger(__name__)

class EthicsService:
    """Service for ethical AI principles and crisis detection"""
    
    def __init__(self):
        self.crisis_keywords = self._load_crisis_keywords()
        self.crisis_patterns = self._load_crisis_patterns()
        logger.info("Ethics service initialized with crisis detection capabilities")
    
    async def detect_crisis(self, text: str) -> bool:
        """
        Detect potential crisis situations in user text
        
        Args:
            text: User input text to analyze
            
        Returns:
            Boolean indicating if crisis was detected
        """
        try:
            text_lower = text.lower()
            
            # Check for direct crisis keywords
            for keyword in self.crisis_keywords:
                if keyword in text_lower:
                    logger.warning(f"Crisis keyword detected: {keyword}")
                    return True
            
            # Check for crisis patterns
            for pattern in self.crisis_patterns:
                if re.search(pattern, text_lower):
                    logger.warning(f"Crisis pattern detected: {pattern}")
                    return True
            
            # Check for severity indicators
            severity_score = self._calculate_severity_score(text_lower)
            if severity_score > 0.7:
                logger.warning(f"High severity score detected: {severity_score}")
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error in crisis detection: {str(e)}")
            # Err on the side of caution
            return False
    
    def get_crisis_resources(self) -> List[str]:
        """Get list of crisis support resources for India"""
        return [
            "KIRAN Mental Health Helpline: 1800-599-0019 (24/7 toll-free)",
            "Vandrevala Foundation: +91 9999 666 555 (24/7 crisis support)",
            "Sneha India Foundation: +91 44 2464 0050 (suicide prevention)",
            "iCall Psychosocial Helpline: +91 9152 987 821 (10 AM - 8 PM, Mon-Sat)",
            "Aasra Helpline: +91 22 2754 6669 (24/7 suicide prevention)",
            "Mental Health Resources India: https://mhindia.org",
            "Crisis lines are available with trained professionals ready to help"
        ]
    
    def get_disclaimer(self) -> str:
        """Get ethical disclaimer for all responses"""
        return ("Please remember: I'm an AI assistant designed to provide support and a listening ear, "
                "but I'm not a replacement for professional therapy, counseling, or medical care. "
                "If you're experiencing a mental health crisis or having thoughts of self-harm, "
                "please reach out to a qualified mental health professional or crisis helpline immediately.")
    
    def _load_crisis_keywords(self) -> List[str]:
        """Load crisis detection keywords"""
        return [
            "suicide", "kill myself", "end my life", "want to die", "suicidal",
            "hurt myself", "self harm", "cut myself", "overdose", "pills",
            "jump off", "hang myself", "shoot myself", "no point living",
            "better off dead", "end it all", "can't go on", "nothing to live for",
            "planning to hurt", "thinking about dying", "thoughts of death",
            "hopeless", "worthless", "burden to everyone", "everyone would be better",
            "permanent solution", "escape the pain", "tired of living"
        ]
    
    def _load_crisis_patterns(self) -> List[str]:
        """Load crisis detection regex patterns"""
        return [
            r"\bi want to (die|kill myself|end it all)\b",
            r"\bi'm going to (hurt myself|kill myself|die)\b",
            r"\bno one (cares|would miss me|loves me)\b",
            r"\bi (can't|cannot) (take it|go on|live) anymore\b",
            r"\b(planning|thinking about|considering) (suicide|killing myself)\b",
            r"\blife (isn't|is not) worth living\b",
            r"\bi'm (tired of|done with|finished with) (living|life)\b"
        ]
    
    def _calculate_severity_score(self, text: str) -> float:
        """Calculate severity score based on multiple indicators"""
        indicators = [
            ("pain", 0.1), ("suffering", 0.1), ("hopeless", 0.3),
            ("worthless", 0.3), ("alone", 0.1), ("desperate", 0.2),
            ("can't take", 0.2), ("overwhelming", 0.1), ("unbearable", 0.2),
            ("no hope", 0.3), ("give up", 0.2), ("pointless", 0.2)
        ]
        
        score = 0.0
        for indicator, weight in indicators:
            if indicator in text:
                score += weight
        
        return min(score, 1.0)  # Cap at 1.0
    
    def validate_response(self, response: str) -> bool:
        """
        Validate that response follows ethical guidelines
        
        Args:
            response: Generated response to validate
            
        Returns:
            Boolean indicating if response is ethically appropriate
        """
        # Check for medical advice patterns
        medical_patterns = [
            r"\btake (medication|pills|drugs)\b",
            r"\bstop taking\b",
            r"\bdiagnose\b", r"\btreatment plan\b",
            r"\bprescribe\b", r"\bmedication for\b"
        ]
        
        for pattern in medical_patterns:
            if re.search(pattern, response.lower()):
                logger.warning(f"Medical advice detected in response: {pattern}")
                return False
        
        return True