import { useState } from "react";
import { useParams } from "wouter";
import ChatSidebar from "../components/chat/ChatSidebar";
import ChatArea from "../components/chat/ChatArea";
import { useChat } from "../hooks/use-chat";

export default function Chat() {
  const { conversationId } = useParams();
  const [selectedConversationId, setSelectedConversationId] = useState<string | undefined>(conversationId);
  
  const {
    messages,
    conversations,
    isLoading,
    isTyping,
    sendMessage,
    createNewConversation,
    selectConversation,
  } = useChat(selectedConversationId);

  const handleNewConversation = () => {
    const newConversationId = createNewConversation();
    setSelectedConversationId(newConversationId);
  };

  const handleSelectConversation = (id: string) => {
    setSelectedConversationId(id);
    selectConversation(id);
  };

  return (
    <div className="flex h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <ChatSidebar
        conversations={conversations}
        selectedConversationId={selectedConversationId}
        onNewConversation={handleNewConversation}
        onSelectConversation={handleSelectConversation}
      />
      <ChatArea
        messages={messages}
        isLoading={isLoading}
        isTyping={isTyping}
        onSendMessage={sendMessage}
      />
    </div>
  );
}
