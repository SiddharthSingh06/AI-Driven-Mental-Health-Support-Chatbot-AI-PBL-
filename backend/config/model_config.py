"""
Model configuration for mental health chat assistant
"""

# Available emotion detection models
EMOTION_MODELS = {
    "go_emotions": {
        "name": "SamLowe/roberta-base-go_emotions",
        "description": "RoBERTa-base with 28 emotion categories, excellent for mental health contexts",
        "emotions": [
            "admiration", "amusement", "anger", "annoyance", "approval", "caring", 
            "confusion", "curiosity", "desire", "disappointment", "disapproval", 
            "disgust", "embarrassment", "excitement", "fear", "gratitude", "grief", 
            "joy", "love", "nervousness", "optimism", "pride", "realization", 
            "relief", "remorse", "sadness", "surprise", "neutral"
        ],
        "pros": ["High accuracy", "Mental health focused", "28 emotion categories"],
        "cons": ["Larger model size", "Slower inference"]
    },
    "distilroberta": {
        "name": "j-hartmann/emotion-english-distilroberta-base",
        "description": "Smaller, faster emotion detection with 6 basic emotions",
        "emotions": ["sadness", "joy", "love", "anger", "fear", "surprise"],
        "pros": ["Fast inference", "Small model size", "Reliable"],
        "cons": ["Limited emotion categories", "Less nuanced"]
    },
    "twitter_emotions": {
        "name": "cardiffnlp/twitter-roberta-base-emotion-multilabel-latest",
        "description": "Multi-label emotion detection trained on Twitter data",
        "emotions": ["anger", "anticipation", "disgust", "fear", "joy", "love", "optimism", "pessimism", "sadness", "surprise", "trust"],
        "pros": ["Multi-label detection", "Social media trained", "Good for informal text"],
        "cons": ["May not be ideal for formal mental health contexts"]
    }
}

# Available response generation models
RESPONSE_MODELS = {
    "dialogpt_large": {
        "name": "microsoft/DialoGPT-large",
        "description": "Large conversational model with better context understanding",
        "pros": ["Better conversation flow", "Good context retention", "More coherent responses"],
        "cons": ["Larger model size", "Higher memory usage"],
        "recommended_for": "General mental health conversations"
    },
    "blenderbot_3b": {
        "name": "facebook/blenderbot-3B",
        "description": "Large empathetic conversational model",
        "pros": ["Very empathetic responses", "Excellent for mental health", "High quality"],
        "cons": ["Very large model", "High memory requirements", "Slower inference"],
        "recommended_for": "High-quality empathetic responses"
    },
    "phi3_mini": {
        "name": "microsoft/Phi-3-mini-4k-instruct",
        "description": "Instruction-tuned model optimized for helpful responses",
        "pros": ["Good balance of quality and speed", "Safety-focused", "Instruction following"],
        "cons": ["May need fine-tuning for mental health context"],
        "recommended_for": "Balanced performance and safety"
    },
    "blenderbot_1b": {
        "name": "facebook/blenderbot-1B-distill",
        "description": "Smaller, faster conversational model (current)",
        "pros": ["Fast inference", "Small model size", "Reliable"],
        "cons": ["Limited response quality", "Less empathetic"],
        "recommended_for": "Quick prototyping and testing"
    },
    "qwen_7b": {
        "name": "Qwen/Qwen2.5-7B-Instruct",
        "description": "Advanced instruction-tuned model with safety features",
        "pros": ["Excellent instruction following", "Safety-focused", "High quality responses"],
        "cons": ["Large model size", "Requires significant resources"],
        "recommended_for": "Production deployment with high quality requirements"
    }
}

# Current model configuration
CURRENT_CONFIG = {
    "emotion_model": "go_emotions",  # Change this to switch emotion models
    "response_model": "dialogpt_large",  # Change this to switch response models
    "enable_model_fallback": True,  # Fall back to template responses if model fails
    "max_response_length": 300,  # Maximum response length in characters
    "confidence_threshold": 0.6,  # Minimum confidence for emotion detection
}

# Model performance settings
PERFORMANCE_CONFIG = {
    "device": "auto",  # "auto", "cpu", "cuda"
    "batch_size": 1,
    "max_length": 512,
    "temperature": 0.7,
    "do_sample": True,
    "pad_token_id": None,  # Will be set automatically
}

# Safety and ethics settings
SAFETY_CONFIG = {
    "enable_crisis_detection": True,
    "crisis_keywords": [
        "suicide", "kill myself", "end it all", "hurt myself", "self harm", 
        "overdose", "die", "death", "cutting", "pills", "jump", "bridge"
    ],
    "enable_content_filtering": True,
    "max_conversation_length": 50,  # Maximum number of conversation turns
    "enable_professional_referral": True,
}

def get_emotion_model_config(model_key: str = None):
    """Get emotion model configuration"""
    if model_key is None:
        model_key = CURRENT_CONFIG["emotion_model"]
    return EMOTION_MODELS.get(model_key, EMOTION_MODELS["go_emotions"])

def get_response_model_config(model_key: str = None):
    """Get response model configuration"""
    if model_key is None:
        model_key = CURRENT_CONFIG["response_model"]
    return RESPONSE_MODELS.get(model_key, RESPONSE_MODELS["dialogpt_large"])

def get_all_supported_emotions():
    """Get all emotions supported by current emotion model"""
    emotion_config = get_emotion_model_config()
    return emotion_config["emotions"]

def switch_models(emotion_model: str = None, response_model: str = None):
    """Switch to different models"""
    if emotion_model and emotion_model in EMOTION_MODELS:
        CURRENT_CONFIG["emotion_model"] = emotion_model
        print(f"✅ Switched to emotion model: {EMOTION_MODELS[emotion_model]['name']}")
    
    if response_model and response_model in RESPONSE_MODELS:
        CURRENT_CONFIG["response_model"] = response_model
        print(f"✅ Switched to response model: {RESPONSE_MODELS[response_model]['name']}")

def print_model_recommendations():
    """Print model recommendations based on use case"""
    print("\n🤖 MODEL RECOMMENDATIONS FOR MENTAL HEALTH ASSISTANT")
    print("=" * 60)
    
    print("\n📊 EMOTION DETECTION MODELS:")
    for key, config in EMOTION_MODELS.items():
        print(f"\n{key.upper()}:")
        print(f"  Model: {config['name']}")
        print(f"  Description: {config['description']}")
        print(f"  Emotions: {len(config['emotions'])} categories")
        print(f"  Pros: {', '.join(config['pros'])}")
        print(f"  Cons: {', '.join(config['cons'])}")
    
    print("\n💬 RESPONSE GENERATION MODELS:")
    for key, config in RESPONSE_MODELS.items():
        print(f"\n{key.upper()}:")
        print(f"  Model: {config['name']}")
        print(f"  Description: {config['description']}")
        print(f"  Pros: {', '.join(config['pros'])}")
        print(f"  Cons: {', '.join(config['cons'])}")
        print(f"  Best for: {config['recommended_for']}")
    
    print(f"\n🎯 CURRENT CONFIGURATION:")
    print(f"  Emotion Model: {get_emotion_model_config()['name']}")
    print(f"  Response Model: {get_response_model_config()['name']}")
    
    print(f"\n💡 RECOMMENDATIONS:")
    print(f"  🏆 Best Overall: go_emotions + blenderbot_3b")
    print(f"  ⚡ Best Performance: distilroberta + dialogpt_large")
    print(f"  🛡️  Best Safety: go_emotions + phi3_mini")
    print(f"  💰 Most Cost-Effective: distilroberta + blenderbot_1b")

if __name__ == "__main__":
    print_model_recommendations()