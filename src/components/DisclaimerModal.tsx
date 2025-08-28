import React from 'react';
import { Shield, X, AlertTriangle } from 'lucide-react';

interface DisclaimerModalProps {
  onClose: () => void;
}

const DisclaimerModal: React.FC<DisclaimerModalProps> = ({ onClose }) => {
  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50 overflow-y-auto">
      <div className="bg-white rounded-2xl max-w-md w-full mx-4 my-8 p-4 sm:p-6 shadow-2xl max-h-[90vh] overflow-y-auto">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-blue-100 rounded-full">
              <Shield className="h-6 w-6 text-blue-600" />
            </div>
            <h2 className="text-xl font-semibold text-gray-800">Important Notice</h2>
          </div>
          <button
            onClick={onClose}
            className="p-1 hover:bg-gray-100 rounded-full transition-colors flex-shrink-0"
          >
            <X className="h-5 w-5 text-gray-500" />
          </button>
        </div>

        <div className="space-y-4">
          <div className="flex items-start space-x-3 p-3 bg-yellow-50 border border-yellow-200 rounded-lg">
            <AlertTriangle className="h-5 w-5 text-yellow-600 mt-0.5 flex-shrink-0" />
            <div>
              <h3 className="font-medium text-yellow-800 mb-1">This is NOT a replacement for professional care</h3>
              <p className="text-sm text-yellow-700">
                This AI chatbot provides emotional support but cannot replace therapy, counseling, or medical treatment.
              </p>
            </div>
          </div>

          <div className="text-sm text-gray-600 space-y-3">
            <p>
              <strong>What this chatbot can do:</strong>
            </p>
            <ul className="list-disc list-inside space-y-1 ml-4">
              <li>Provide a listening ear and emotional support</li>
              <li>Recognize emotions and respond empathetically</li>
              <li>Offer coping strategies and wellness tips</li>
              <li>Connect you with crisis resources when needed</li>
            </ul>

            <p>
              <strong>What this chatbot cannot do:</strong>
            </p>
            <ul className="list-disc list-inside space-y-1 ml-4">
              <li>Provide medical diagnosis or treatment</li>
              <li>Prescribe medications</li>
              <li>Replace professional therapy or counseling</li>
              <li>Handle emergency situations</li>
            </ul>
          </div>

          <div className="bg-red-50 border border-red-200 rounded-lg p-3">
            <h3 className="font-medium text-red-800 mb-2">⚠️ In Crisis?</h3>
            <p className="text-sm text-red-700 mb-2">
              If you're having thoughts of self-harm or suicide, please contact:
            </p>
            <ul className="text-sm text-red-700 space-y-1">
              <li>• <strong>1800-599-0019</strong> - KIRAN Mental Health Helpline (24/7)</li>
              <li>• <strong>+91 9999 666 555</strong> - Vandrevala Foundation (24/7)</li>
              <li>• <strong>100</strong> - Police Emergency Services</li>
              <li>• <strong>108</strong> - Medical Emergency Services</li>
            </ul>
          </div>
        </div>

        <div className="mt-6 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 sm:px-6 py-2 bg-gradient-to-r from-blue-600 to-green-600 text-white rounded-lg hover:from-blue-700 hover:to-green-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-all duration-200 text-sm sm:text-base"
          >
            I Understand
          </button>
        </div>
      </div>
    </div>
  );
};

export default DisclaimerModal;