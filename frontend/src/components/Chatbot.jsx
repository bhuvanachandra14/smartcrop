import React, { useState, useRef, useEffect } from 'react';
import './Chatbot.css';

export default function Chatbot() {
    const [messages, setMessages] = useState([{ sender: 'bot', text: 'Hello! I am your Smart Advisory Assistant. How can I help you today?' }]);
    const [input, setInput] = useState('');
    const [isListening, setIsListening] = useState(false);
    const [isLoading, setIsLoading] = useState(false);
    const messagesEndRef = useRef(null);
    const recognitionRef = useRef(null);

    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages, isLoading]);

    useEffect(() => {
        // Initialize Speech Recognition
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRecognition) {
            const recognition = new SpeechRecognition();
            recognition.continuous = false;
            recognition.interimResults = false;
            recognition.lang = 'en-US';

            recognition.onresult = (event) => {
                const text = event.results[0][0].transcript;
                setInput(text);
                setIsListening(false);
            };

            recognition.onerror = () => setIsListening(false);
            recognition.onend = () => setIsListening(false);

            recognitionRef.current = recognition;
        }
    }, []);

    const toggleListen = () => {
        if (isListening) {
            recognitionRef.current?.stop();
            setIsListening(false);
        } else {
            recognitionRef.current?.start();
            setIsListening(true);
        }
    };

    const handleSend = async () => {
        if (!input.trim() || isLoading) return;
        const newMsg = { sender: 'user', text: input };
        setMessages(prev => [...prev, newMsg]);
        setInput('');
        setIsLoading(true);

        try {
            const res = await fetch('http://127.0.0.1:8000/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: newMsg.text, language: 'en' })
            });
            const data = await res.json();
            setMessages(prev => [...prev, { sender: 'bot', text: data.reply }]);
            setIsLoading(false);
            
            // Text to speech
            const utterance = new SpeechSynthesisUtterance(data.reply);
            window.speechSynthesis.speak(utterance);
        } catch (error) {
            setMessages(prev => [...prev, { sender: 'bot', text: "Sorry, I'm having trouble connecting to the advisory server. Please check if your Internet is stable." }]);
            setIsLoading(false);
        }
    };

    return (
        <div className="chatbot-container animate-enter">
            <h2 style={{color: 'var(--primary-dark)', marginBottom: '1rem'}}>AI Advisory 🎙️</h2>
            <div className="chat-window glass">
                <div className="messages">
                    {messages.map((msg, index) => (
                        <div key={index} className={`message ${msg.sender}`}>
                            <div className="message-bubble">
                                {msg.text}
                            </div>
                        </div>
                    ))}
                    {isLoading && (
                        <div className="message bot">
                            <div className="message-bubble thinking">
                                <span>.</span><span>.</span><span>.</span>
                            </div>
                        </div>
                    )}
                    <div ref={messagesEndRef} />
                </div>
                
                <div className="chat-input-area">
                    <button 
                        className={`mic-btn ${isListening ? 'listening' : ''}`} 
                        onClick={toggleListen}
                        title="Voice Input"
                    >
                        🎤
                    </button>
                    <input 
                        type="text" 
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        placeholder="Ask me anything..."
                        onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                    />
                    <button className="send-btn btn-primary" onClick={handleSend}>Send</button>
                </div>
            </div>
        </div>
    );
}
