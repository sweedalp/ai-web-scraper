import React from 'react';

const LoadingSpinner = ({ message = 'Processing...', fullScreen = false }) => {
  const containerClass = fullScreen
    ? 'fixed inset-0 bg-black/50 flex items-center justify-center z-50'
    : 'flex items-center justify-center py-12';

  return (
    <div className={containerClass}>
      <div className="bg-white rounded-xl shadow-2xl p-8 flex flex-col items-center space-y-4">
        {/* Animated spinner */}
        <div className="relative w-20 h-20">
          {/* Outer ring */}
          <div className="absolute inset-0 border-4 border-primary-200 rounded-full"></div>
          {/* Spinning ring */}
          <div className="absolute inset-0 border-4 border-primary-600 rounded-full border-t-transparent animate-spin"></div>
          {/* Inner dot */}
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="w-3 h-3 bg-primary-600 rounded-full animate-pulse"></div>
          </div>
        </div>

        {/* Message */}
        <div className="text-center">
          <p className="text-lg font-semibold text-gray-800">{message}</p>
          <div className="flex space-x-1 mt-2 justify-center">
            <div className="w-2 h-2 bg-primary-600 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
            <div className="w-2 h-2 bg-primary-600 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
            <div className="w-2 h-2 bg-primary-600 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
          </div>
        </div>

        {/* Cursor activity indicator */}
        <div className="text-sm text-gray-500 mt-2">
          <div className="flex items-center space-x-2">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
            <span>System Active</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LoadingSpinner;
