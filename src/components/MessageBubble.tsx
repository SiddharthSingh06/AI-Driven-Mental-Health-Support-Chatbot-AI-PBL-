import React from 'react';
import { Bot, User, AlertTriangle, Heart } from 'lucide-react';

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

interface MessageBubbleProps {
  message: Message;
}

const MessageBubble: React.FC<MessageBubbleProps> = ({ message }) => {
  const getEmotionColor = (emotion?: string) => {
    switch (emotion) {
      case 'sadness': return 'text-blue-600';
      case 'anger': return 'text-red-600';
      case 'fear': return 'text-yellow-600';
      case 'joy': return 'text-green-600';
      case 'surprise': return 'text-purple-600';
      default: return 'text-gray-600';
    }
  };

  const getEmotionBg = (emotion?: string) => {
    switch (emotion) {
      case 'sadness': return 'bg-blue-50 border-blue-200';
      case 'anger': return 'bg-red-50 border-red-200';
      case 'fear': return 'bg-yellow-50 border-yellow-200';
      case 'joy': return 'bg-green-50 border-green-200';
      case 'surprise': return 'bg-purple-50 border-purple-200';
      default: return 'bg-gray-50 border-gray-200';
    }
  };

  const formatTime = (date: Date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className={`flex ${message.isUser ? 'justify-end' : 'justify-start'}`}>
      <div className={`flex space-x-3 max-w-3xl ${message.isUser ? 'flex-row-reverse space-x-reverse' : ''}`}>
        {/* Avatar */}
        <div className={`flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center ${
          message.isUser 
            ? 'bg-gradient-to-r from-blue-600 to-green-600' 
            : message.isCrisis 
              ? 'bg-red-100' 
              : 'bg-gradient-to-r from-green-600 to-blue-600'
        }`}>
          {message.isUser ? (
            <User className="h-5 w-5 text-white" />
          ) : message.isCrisis ? (
            <AlertTriangle className="h-5 w-5 text-red-600" />
          ) : (
            <Heart className="h-5 w-5 text-white" />
          )}
        </div>

        {/* Message Content */}
        <div className={`flex flex-col space-y-1 ${message.isUser ? 'items-end' : 'items-start'}`}>
          <div className={`p-4 rounded-2xl ${
            message.isUser
              ? 'bg-gradient-to-r from-blue-600 to-green-600 text-white'
              : message.isCrisis
                ? 'bg-red-50 border border-red-200'
                : 'bg-white border border-gray-200 shadow-sm'
          }`}>
            <p className={`text-sm leading-relaxed ${
              message.isUser ? 'text-white' : message.isCrisis ? 'text-red-800' : 'text-gray-800'
            }`}>
              {message.text.split('\n').map((line, index) => (
                <React.Fragment key={index}>
                  {line}
                  {index < message.text.split('\n').length - 1 && <br />}
                </React.Fragment>
              ))}
            </p>
          </div>

          {/* Emotion & Time Info */}
          <div className={`flex items-center space-x-2 text-xs ${message.isUser ? 'flex-row-reverse space-x-reverse' : ''}`}>
            <span className="text-gray-500">{formatTime(message.timestamp)}</span>
            
            {!message.isUser && message.emotion && (
              <>
                <span className="text-gray-400">•</span>
                <div className={`px-2 py-1 rounded-full border ${getEmotionBg(message.emotion)}`}>
                  <span className={`font-medium ${getEmotionColor(message.emotion)}`}>
                    {message.emotion}
                  </span>
                  {message.confidence && (
                    <span className="text-gray-500 ml-1">
                      ({Math.round(message.confidence * 100)}%)
                    </span>
                  )}
                </div>
              </>
            )}
          </div>

          {/* Support Resources for Crisis Messages */}
          {message.supportResources && message.supportResources.length > 0 && (
            <div className="mt-3 p-3 bg-blue-50 border border-blue-200 rounded-lg">
              <h4 className="text-sm font-medium text-blue-800 mb-2">Immediate Support Resources:</h4>
              <ul className="text-xs text-blue-700 space-y-1">
                {message.supportResources.map((resource, index) => (
                  <li key={index}>• {resource}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default MessageBubble;