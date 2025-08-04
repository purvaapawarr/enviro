import { User } from "lucide-react";
import SourceCitation from "./SourceCitation";
import type { Message } from "@shared/schema";

interface MessageBubbleProps {
  message: Message;
  isLatest: boolean;
}

export default function MessageBubble({ message, isLatest }: MessageBubbleProps) {
  const isUser = message.role === "user";
  const formatTime = (date: string) => {
    return new Date(date).toLocaleTimeString("en-US", {
      hour: "numeric",
      minute: "2-digit",
      hour12: true,
    });
  };

  if (isUser) {
    return (
      <div className="flex space-x-3 justify-end animate-slide-up">
        <div className="flex-1 max-w-3xl">
          <div className="enviro-gradient text-white rounded-2xl rounded-tr-sm p-4 shadow-sm">
            <p className="whitespace-pre-wrap">{message.content}</p>
          </div>
          <p className="text-xs text-gray-400 mt-2 text-right">
            {formatTime(message.createdAt!)}
          </p>
        </div>
        <div className="w-8 h-8 bg-enviro-blue rounded-lg flex items-center justify-center flex-shrink-0">
          <User className="text-white" size={14} />
        </div>
      </div>
    );
  }

  return (
    <div className="flex space-x-3 animate-fade-in">
      <div className="w-8 h-8 enviro-gradient rounded-lg flex items-center justify-center flex-shrink-0">
        <span className="text-white text-sm">🤖</span>
      </div>
      <div className="flex-1">
        <div className="bg-white rounded-2xl rounded-tl-sm p-4 shadow-sm border border-gray-100">
          <div className="whitespace-pre-wrap enviro-charcoal">
            {message.content}
          </div>
          
          {/* Source Citations */}
          {message.sources && message.sources.length > 0 && (
            <SourceCitation sources={message.sources} />
          )}
        </div>
        <p className="text-xs text-gray-400 mt-2">
          {formatTime(message.createdAt!)}
        </p>
      </div>
    </div>
  );
}
