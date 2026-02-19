import React from 'react';
import { FaRobot, FaGithub } from 'react-icons/fa';

const Header = () => {
  return (
    <header className="bg-gradient-to-r from-primary-600 to-primary-800 text-white shadow-xl">
      <div className="container mx-auto px-4 py-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="bg-white p-2 rounded-lg">
              <FaRobot className="text-primary-600 text-3xl" />
            </div>
            <div>
              <h1 className="text-2xl md:text-3xl font-bold">
                AI Web Scraper & Summarizer
              </h1>
              <p className="text-primary-100 text-sm md:text-base">
                Enterprise Research Agent for Knowledge Management
              </p>
            </div>
          </div>
          
          <a
            href="https://github.com"
            target="_blank"
            rel="noopener noreferrer"
            className="hidden md:flex items-center space-x-2 bg-white/10 hover:bg-white/20 px-4 py-2 rounded-lg transition-all duration-200"
          >
            <FaGithub className="text-xl" />
            <span>GitHub</span>
          </a>
        </div>
      </div>
    </header>
  );
};

export default Header;
