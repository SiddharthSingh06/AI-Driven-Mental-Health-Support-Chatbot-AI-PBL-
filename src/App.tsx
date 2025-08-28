import React, { useState } from "react";
import {
  Send,
  Heart,
  Shield,
  MessageCircle,
  AlertTriangle,
} from "lucide-react";
import ChatInterface from "./components/ChatInterface";
import Header from "./components/Header";
import DisclaimerModal from "./components/DisclaimerModal";
import CrisisResources from "./components/CrisisResources";

interface Message {
  id: string;
  text: string;
  isUser: boolean;
  emotion?: string;
  confidence?: number;
  isCrisis?: boolean;
  timestamp: Date;
  supportResources?: string[];
}

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      text: "Namaste! I'm here to listen and provide emotional support. How are you feeling today?",
      isUser: false,
      timestamp: new Date(),
    },
  ]);
  const [isLoading, setIsLoading] = useState(false);
  const [showDisclaimer, setShowDisclaimer] = useState(true);
  const [showCrisisResources, setShowCrisisResources] = useState(false);

  const sendMessage = async (text: string) => {
    const userMessage: Message = {
      id: Date.now().toString(),
      text,
      isUser: true,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Connect to the real FastAPI backend with AI models
      console.log("🚀 Sending message to AI backend:", text);

      const response = await fetch("http://localhost:8000/api/v1/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const aiResponse = await response.json();
      console.log("🤖 AI Response received:", aiResponse);

      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: aiResponse.response,
        isUser: false,
        emotion: aiResponse.emotion_detected.emotion,
        confidence: aiResponse.emotion_detected.confidence,
        isCrisis: aiResponse.is_crisis,
        timestamp: new Date(),
        supportResources: aiResponse.support_resources,
      };

      setMessages((prev) => [...prev, botMessage]);

      if (aiResponse.is_crisis) {
        setShowCrisisResources(true);
      }
    } catch (error) {
      console.error("Error sending message:", error);
      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: "I'm having trouble connecting right now. Please try again, or reach out to a mental health professional if you need immediate support. For crisis support in India, you can call KIRAN Mental Health Helpline at 1800-599-0019.",
        isUser: false,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  // Mock function to simulate backend response
  const mockChatResponse = async (text: string) => {
    await new Promise((resolve) => setTimeout(resolve, 1000)); // Simulate API delay

    const textLower = text.toLowerCase();

    if (
      textLower.includes("suicide") ||
      textLower.includes("kill myself") ||
      textLower.includes("hurt myself")
    ) {
      return {
        response:
          "I'm really concerned about what you're going through right now. Your feelings are valid, and you deserve support. Please know that there are people who want to help you.\n\nImmediate Support Available in India:\n• KIRAN Mental Health Helpline: 1800-599-0019\n• Vandrevala Foundation: +91 9999 666 555",
        emotion_detected: { emotion: "sadness", confidence: 0.9 },
        is_crisis: true,
        support_resources: [
          "KIRAN Mental Health Helpline: 1800-599-0019",
          "Vandrevala Foundation: +91 9999 666 555",
        ],
      };
    } else if (
      textLower.includes("sad") ||
      textLower.includes("depressed") ||
      textLower.includes("down")
    ) {
      return {
        response:
          "I can really hear the sadness in what you're sharing. It's okay to feel this way, and it takes courage to express these feelings. Remember, I'm here to listen, but I'm not a replacement for professional therapy or counseling.",
        emotion_detected: { emotion: "sadness", confidence: 0.85 },
        is_crisis: false,
        support_resources: null,
      };
    } else if (
      textLower.includes("angry") ||
      textLower.includes("mad") ||
      textLower.includes("frustrated")
    ) {
      return {
        response:
          "I can hear the frustration and anger in your words, and those feelings are completely valid. Anger often comes from a place of caring deeply about something, and it sounds like something important to you has been affected. Remember, while I'm here to listen and provide support, I'm not a replacement for professional therapy or counseling.",
        emotion_detected: { emotion: "anger", confidence: 0.8 },
        is_crisis: false,
        support_resources: null,
      };
    } else if (
      textLower.includes("scared") ||
      textLower.includes("anxious") ||
      textLower.includes("worried")
    ) {
      return {
        response:
          "I can hear the fear and anxiety in what you're sharing, and I want you to know that these feelings are completely understandable. Fear can be so overwhelming, but you're not facing this alone. Remember, while I'm here to listen and provide support, I'm not a replacement for professional therapy or counseling.",
        emotion_detected: { emotion: "fear", confidence: 0.75 },
        is_crisis: false,
        support_resources: null,
      };
    } else if (
      textLower.includes("happy") ||
      textLower.includes("excited") ||
      textLower.includes("love") ||
      textLower.includes("amazing")
    ) {
      return {
        response:
          "I can hear the happiness and joy in your message, and it's absolutely wonderful! Your positive energy is really coming through, and it's so nice to connect with you when you're feeling good. Remember, while I'm here to listen and provide support, I'm not a replacement for professional therapy or counseling.",
        emotion_detected: { emotion: "joy", confidence: 0.85 },
        is_crisis: false,
        support_resources: null,
      };
    } else {
      return {
        response:
          "Thank you for sharing with me. I'm here to listen and support you through whatever you're experiencing. Your feelings and experiences matter. Remember, while I'm here to listen and provide support, I'm not a replacement for professional therapy or counseling.",
        emotion_detected: { emotion: "sadness", confidence: 0.6 },
        is_crisis: false,
        support_resources: null,
      };
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-green-50">
      <Header />

      <div className="container mx-auto px-4 py-8 max-w-4xl">
        <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
          <div className="bg-gradient-to-r from-blue-600 to-green-600 px-6 py-4">
            <div className="flex items-center space-x-3">
              <div className="p-2 bg-white/20 rounded-full">
                <Heart className="h-6 w-6 text-white" />
              </div>
              <div>
                <h2 className="text-xl font-semibold text-white">
                  Mental Health Support Chat
                </h2>
                <p className="text-blue-100 text-sm">
                  A safe space for emotional support
                </p>
              </div>
            </div>
          </div>

          <ChatInterface
            messages={messages}
            onSendMessage={sendMessage}
            isLoading={isLoading}
          />
        </div>

        {/* Crisis Resources Panel */}
        {showCrisisResources && (
          <div className="mt-6">
            <CrisisResources onClose={() => setShowCrisisResources(false)} />
          </div>
        )}

        {/* Features Overview */}
        <div className="mt-8 grid md:grid-cols-3 gap-6">
          <div className="bg-white p-6 rounded-xl shadow-md">
            <div className="flex items-center space-x-3 mb-3">
              <div className="p-2 bg-blue-100 rounded-full">
                <MessageCircle className="h-5 w-5 text-blue-600" />
              </div>
              <h3 className="font-semibold text-gray-800">
                Emotion Recognition
              </h3>
            </div>
            <p className="text-gray-600 text-sm">
              Advanced AI analyzes your emotions to provide appropriate support
              and empathetic responses.
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow-md">
            <div className="flex items-center space-x-3 mb-3">
              <div className="p-2 bg-green-100 rounded-full">
                <Shield className="h-5 w-5 text-green-600" />
              </div>
              <h3 className="font-semibold text-gray-800">Crisis Detection</h3>
            </div>
            <p className="text-gray-600 text-sm">
              Automatic crisis detection with immediate access to professional
              support resources.
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow-md">
            <div className="flex items-center space-x-3 mb-3">
              <div className="p-2 bg-purple-100 rounded-full">
                <AlertTriangle className="h-5 w-5 text-purple-600" />
              </div>
              <h3 className="font-semibold text-gray-800">Ethical AI</h3>
            </div>
            <p className="text-gray-600 text-sm">
              Built with ethical principles - provides support while maintaining
              professional boundaries.
            </p>
          </div>
        </div>
      </div>

      {/* Disclaimer Modal */}
      {showDisclaimer && (
        <DisclaimerModal onClose={() => setShowDisclaimer(false)} />
      )}
    </div>
  );
}

export default App;
