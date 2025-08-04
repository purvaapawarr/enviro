import { useState, useRef, useEffect } from "react";
import { Send, Paperclip } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import MessageBubble from "./MessageBubble";
import TypingIndicator from "./TypingIndicator";
import type { Message } from "@shared/schema";

interface ChatAreaProps {
  messages: Message[];
  isLoading: boolean;
  isTyping: boolean;
  onSendMessage: (message: string) => Promise<void>;
}

const SUGGESTED_QUESTIONS = [
  "What is Phase I ESA?",
  "Soil testing procedures",
  "Laboratory capabilities",
  "Air quality testing services",
  "Environmental compliance requirements",
];

export default function ChatArea({
  messages,
  isLoading,
  isTyping,
  onSendMessage,
}: ChatAreaProps) {
  const [inputValue, setInputValue] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isTyping]);

  const handleSubmit = async (e?: React.FormEvent) => {
    e?.preventDefault();
    
    if (!inputValue.trim() || isSubmitting) return;

    const message = inputValue.trim();
    setInputValue("");
    setIsSubmitting(true);

    try {
      await onSendMessage(message);
    } catch (error) {
      console.error("Failed to send message:", error);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  const handleSuggestedQuestion = (question: string) => {
    setInputValue(question);
    textareaRef.current?.focus();
  };

  // Auto-resize textarea
  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 128)}px`;
    }
  }, [inputValue]);

  return (
    <div className="flex-1 flex flex-col">
      {/* Chat Header */}
      <div className="bg-white border-b border-gray-200 p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-xl font-semibold enviro-charcoal">
              Environmental Testing Assistant
            </h2>
            <p className="text-sm text-gray-500">
              Ask me anything about EnviroTest Construct's services and capabilities
            </p>
          </div>
          <div className="flex items-center space-x-3">
            <div className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-enviro-green rounded-full animate-pulse"></div>
              <span className="text-sm text-gray-500">Online</span>
            </div>
          </div>
        </div>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {/* Welcome Message */}
        {messages.length === 0 && (
          <div className="flex space-x-3 animate-fade-in">
            <div className="w-8 h-8 enviro-gradient rounded-lg flex items-center justify-center flex-shrink-0">
              <span className="text-white text-sm">🤖</span>
            </div>
            <div className="flex-1">
              <div className="bg-white rounded-2xl rounded-tl-sm p-4 shadow-sm border border-gray-100">
                <p className="enviro-charcoal">
                  Welcome! I'm your EnviroTest Construct AI assistant. I can help you with:
                </p>
                <ul className="list-disc list-inside mt-3 space-y-1 text-sm text-gray-600">
                  <li>Air quality testing procedures and regulations</li>
                  <li>Soil and groundwater analysis methods</li>
                  <li>Environmental compliance requirements</li>
                  <li>Laboratory services and capabilities</li>
                  <li>Project planning and consulting</li>
                </ul>
                <p className="mt-3 text-sm text-gray-500">How can I assist you today?</p>
              </div>
            </div>
          </div>
        )}

        {/* Messages */}
        {messages.map((message, index) => (
          <MessageBubble
            key={message.id}
            message={message}
            isLatest={index === messages.length - 1}
          />
        ))}

        {/* Typing Indicator */}
        {isTyping && <TypingIndicator />}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="bg-white border-t border-gray-200 p-6">
        {/* Suggested Questions */}
        {messages.length === 0 && (
          <div className="mb-4">
            <div className="flex flex-wrap gap-2">
              {SUGGESTED_QUESTIONS.map((question) => (
                <button
                  key={question}
                  onClick={() => handleSuggestedQuestion(question)}
                  className="px-3 py-1.5 bg-gray-100 hover:bg-gray-200 text-gray-600 text-sm rounded-full transition-colors"
                >
                  {question}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Input Form */}
        <form onSubmit={handleSubmit} className="relative">
          <div className="flex space-x-3">
            <div className="flex-1 relative">
              <Textarea
                ref={textareaRef}
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder="Ask me about environmental testing services, procedures, or compliance requirements..."
                className="w-full resize-none rounded-xl border border-gray-200 focus:border-enviro-teal focus:ring-2 focus:ring-enviro-teal/20 outline-none p-4 pr-12 min-h-[60px] max-h-32"
                disabled={isSubmitting}
              />
              <button
                type="button"
                className="absolute right-3 top-3 text-gray-400 hover:text-enviro-teal transition-colors"
              >
                <Paperclip size={16} />
              </button>
            </div>
            <Button
              type="submit"
              disabled={!inputValue.trim() || isSubmitting}
              className="enviro-gradient text-white px-6 py-4 rounded-xl hover:shadow-lg transition-all duration-200 flex items-center justify-center"
            >
              <Send size={16} />
            </Button>
          </div>
          
          {/* Character count and status */}
          <div className="flex justify-between items-center mt-2 text-xs text-gray-400">
            <span>Powered by advanced RAG technology</span>
            <span>{inputValue.length}/2000</span>
          </div>
        </form>
      </div>
    </div>
  );
}
