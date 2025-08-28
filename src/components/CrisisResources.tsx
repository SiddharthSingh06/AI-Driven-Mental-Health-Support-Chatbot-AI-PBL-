import React from "react";
import { Phone, MessageSquare, Globe, X, AlertTriangle } from "lucide-react";

interface CrisisResourcesProps {
  onClose: () => void;
}

const CrisisResources: React.FC<CrisisResourcesProps> = ({ onClose }) => {
  const resources = [
    {
      name: "KIRAN Mental Health Helpline",
      contact: "1800-599-0019",
      type: "phone",
      description:
        "24/7 toll-free mental health helpline by Ministry of Health & Family Welfare, Government of India",
      icon: Phone,
    },
    {
      name: "Vandrevala Foundation Helpline",
      contact: "+91 9999 666 555",
      type: "phone",
      description: "24/7 crisis support and counseling services across India",
      icon: Phone,
    },
    {
      name: "Sneha India Foundation",
      contact: "+91 44 2464 0050",
      type: "phone",
      description:
        "Suicide prevention and emotional support helpline (Chennai-based, serves all India)",
      icon: Phone,
    },
    {
      name: "iCall Psychosocial Helpline",
      contact: "+91 9152 987 821",
      type: "phone",
      description:
        "Professional counseling service by TISS Mumbai (10 AM - 8 PM, Mon-Sat)",
      icon: Phone,
    },
    {
      name: "Aasra Helpline",
      contact: "+91 22 2754 6669",
      type: "phone",
      description: "24/7 suicide prevention helpline based in Mumbai",
      icon: Phone,
    },
    {
      name: "Mental Health Resources India",
      contact: "mhindia.org",
      type: "web",
      description:
        "Comprehensive mental health resources and helpline directory for India",
      icon: Globe,
    },
  ];

  return (
    <div className="bg-red-50 border-2 border-red-200 rounded-2xl p-6 shadow-lg">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-3">
          <div className="p-2 bg-red-100 rounded-full">
            <AlertTriangle className="h-6 w-6 text-red-600" />
          </div>
          <h2 className="text-xl font-semibold text-red-800">
            Crisis Support Resources
          </h2>
        </div>
        <button
          onClick={onClose}
          className="p-1 hover:bg-red-100 rounded-full transition-colors"
        >
          <X className="h-5 w-5 text-red-600" />
        </button>
      </div>

      <div className="mb-4 p-3 bg-red-100 border border-red-300 rounded-lg">
        <p className="text-red-800 font-medium mb-1">
          🆘 Immediate Help Available
        </p>
        <p className="text-sm text-red-700">
          These resources provide immediate, professional support. You don't
          have to face this alone.
        </p>
      </div>

      <div className="grid gap-4">
        {resources.map((resource, index) => {
          const IconComponent = resource.icon;
          return (
            <div
              key={index}
              className="bg-white border border-red-200 rounded-lg p-4 hover:shadow-md transition-shadow"
            >
              <div className="flex items-start space-x-3">
                <div className="p-2 bg-red-100 rounded-full flex-shrink-0">
                  <IconComponent className="h-5 w-5 text-red-600" />
                </div>
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-800 mb-1">
                    {resource.name}
                  </h3>
                  <p className="text-red-600 font-mono text-lg mb-2">
                    {resource.contact}
                  </p>
                  <p className="text-sm text-gray-600">
                    {resource.description}
                  </p>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded-lg">
        <p className="text-sm text-blue-800">
          <strong>Remember:</strong> Reaching out for help is a sign of
          strength, not weakness. These trained professionals are here
          specifically to help people through difficult times.
        </p>
      </div>
    </div>
  );
};

export default CrisisResources;
