import React, { useState, useEffect, useRef } from 'react';
import { chatService } from '../services/api';
import '../styles/ChatInterface.css';

function ChatInterface() {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [apiStatus, setApiStatus] = useState('checking');
  const messagesEndRef = useRef(null);

  // Check API health on mount
  useEffect(() => {
    checkApiHealth();
  }, []);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const checkApiHealth = async () => {
    try {
      await chatService.healthCheck();
      setApiStatus('connected');
    } catch (err) {
      setApiStatus('disconnected');
      setError('Cannot connect to backend API. Make sure FastAPI server is running on port 8000.');
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    
    if (!inputValue.trim() || apiStatus !== 'connected') {
      return;
    }

    const userMessage = inputValue;
    setInputValue('');
    setLoading(true);
    setError(null);

    try {
      // Add user message to UI immediately
      setMessages((prev) => [
        ...prev,
        { role: 'user', content: userMessage, timestamp: new Date().toISOString() },
      ]);

      // Send to API
      const response = await chatService.sendMessage(userMessage, conversationId);

      // Set conversation ID from response
      if (!conversationId) {
        setConversationId(response.conversation_id);
      }

      // Add assistant message to UI
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: response.assistant_message, timestamp: response.timestamp },
      ]);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to send message. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleClearConversation = async () => {
    if (conversationId) {
      try {
        await chatService.clearConversation(conversationId);
        setMessages([]);
        setConversationId(null);
        setError(null);
      } catch (err) {
        setError('Failed to clear conversation.');
      }
    }
  };

  const features = [
    { icon: '🔍', name: 'Web Search', desc: 'Real-time information & current events' },
    { icon: '📧', name: 'Google Mail', desc: 'Read, send & manage emails' },
    { icon: '📅', name: 'Google Calendar', desc: 'Create & fetch calendar events' },
    { icon: '💰', name: 'Expense Tracking', desc: 'Add & analyze expenses with Google Sheets' },
    { icon: '📝', name: 'Google Docs', desc: 'Create & manage notes & documents' },
    { icon: '✅', name: 'Google Tasks', desc: 'Create, delete & manage tasks' },
  ];

  return (
    <div className="chat-container">
      {/* Header Section */}
      <header className="chat-header">
        <div className="header-content">
          <div className="title-section">
            <h1>Personal Assistant</h1>
            <p className="subtitle">Developed by n8n</p>
          </div>
          <div className={`status-badge ${apiStatus}`}>
            {apiStatus === 'connected' ? '✓ Connected' : '✗ Disconnected'}
          </div>
        </div>
      </header>

      {/* Features Section */}
      <div className="features-section">
        <div className="features-grid">
          {features.map((feature, index) => (
            <div key={index} className="feature-card">
              <div className="feature-icon">{feature.icon}</div>
              <div className="feature-info">
                <h4>{feature.name}</h4>
                <p>{feature.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️ {error}</span>
        </div>
      )}

      {/* Messages Container */}
      <div className="messages-container">
        {messages.length === 0 ? (
          <div className="welcome-message">
            <h2>Your intelligent personal assistant is online. ✨</h2>
            <p>Powered by automation, your AI companion helps you manage information, communication, planning, and everyday tasks effortlessly.</p>
          </div>
        ) : (
          messages.map((msg, index) => (
            <div key={index} className={`message ${msg.role}`}>
              <div className="message-content">
                {msg.content}
              </div>
              <div className="message-time">
                {new Date(msg.timestamp).toLocaleTimeString()}
              </div>
            </div>
          ))
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Container */}
      <div className="input-container">
        <form onSubmit={handleSendMessage} className="chat-form">
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder="Type your message here..."
            disabled={loading || apiStatus !== 'connected'}
            className="message-input"
          />
          <button
            type="submit"
            disabled={loading || !inputValue.trim() || apiStatus !== 'connected'}
            className="send-button"
          >
            {loading ? '⏳' : '📤'}
          </button>
        </form>

        {conversationId && (
          <button
            onClick={handleClearConversation}
            className="clear-button"
          >
            Clear Chat
          </button>
        )}
      </div>
    </div>
  );
}

export default ChatInterface;
