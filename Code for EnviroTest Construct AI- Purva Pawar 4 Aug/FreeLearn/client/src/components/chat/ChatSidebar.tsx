import { Leaf, Plus, User, Settings } from "lucide-react";
import { Button } from "@/components/ui/button";
import type { Conversation } from "@shared/schema";

interface ChatSidebarProps {
  conversations: Conversation[];
  selectedConversationId?: string;
  onNewConversation: () => void;
  onSelectConversation: (id: string) => void;
}

export default function ChatSidebar({
  conversations,
  selectedConversationId,
  onNewConversation,
  onSelectConversation,
}: ChatSidebarProps) {
  const formatDate = (date: Date) => {
    const now = new Date();
    const diff = now.getTime() - date.getTime();
    const days = Math.floor(diff / (1000 * 60 * 60 * 24));
    
    if (days === 0) return "Today";
    if (days === 1) return "Yesterday";
    if (days < 7) return `${days} days ago`;
    return date.toLocaleDateString();
  };

  return (
    <div className="w-80 bg-white border-r border-gray-200 flex flex-col shadow-lg">
      {/* Header */}
      <div className="p-6 border-b border-gray-100">
        <div className="flex items-center space-x-3 mb-4">
          <div className="w-10 h-10 enviro-gradient rounded-lg flex items-center justify-center">
            <Leaf className="text-white" size={20} />
          </div>
          <div>
            <h1 className="text-lg font-semibold enviro-charcoal">EnviroTest AI</h1>
            <p className="text-sm text-gray-500">Environmental Testing Assistant</p>
          </div>
        </div>
        
        <Button
          onClick={onNewConversation}
          className="w-full enviro-gradient text-white hover:shadow-lg transition-all duration-200"
        >
          <Plus size={16} className="mr-2" />
          New Conversation
        </Button>
      </div>

      {/* Chat History */}
      <div className="flex-1 overflow-y-auto p-4">
        <h3 className="text-sm font-medium text-gray-400 uppercase tracking-wide mb-3">
          Recent Conversations
        </h3>
        <div className="space-y-2">
          {conversations.map((conversation) => (
            <button
              key={conversation.id}
              onClick={() => onSelectConversation(conversation.id)}
              className={`w-full p-3 rounded-lg text-left transition-colors group ${
                selectedConversationId === conversation.id
                  ? "bg-blue-50 border border-blue-200"
                  : "hover:bg-gray-50"
              }`}
            >
              <p className="text-sm font-medium enviro-charcoal truncate">
                {conversation.title}
              </p>
              <p className="text-xs text-gray-500 mt-1">
                {formatDate(new Date(conversation.updatedAt || conversation.createdAt!))}
              </p>
            </button>
          ))}
        </div>
      </div>

      {/* User Profile */}
      <div className="p-4 border-t border-gray-100">
        <div className="flex items-center space-x-3">
          <div className="w-8 h-8 bg-enviro-blue rounded-full flex items-center justify-center">
            <User className="text-white" size={14} />
          </div>
          <div className="flex-1">
            <p className="text-sm font-medium enviro-charcoal">Technical User</p>
            <p className="text-xs text-gray-500">Environmental Specialist</p>
          </div>
          <button className="text-gray-400 hover:text-gray-600">
            <Settings size={16} />
          </button>
        </div>
      </div>
    </div>
  );
}
