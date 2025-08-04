import { useState, useCallback } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { apiRequest } from "@/lib/queryClient";
import { useToast } from "@/hooks/use-toast";
import type { Message, Conversation, ChatRequest, ChatResponse } from "@shared/schema";

export function useChat(conversationId?: string) {
  const [isTyping, setIsTyping] = useState(false);
  const queryClient = useQueryClient();
  const { toast } = useToast();

  // Fetch conversations
  const { data: conversations = [] } = useQuery<Conversation[]>({
    queryKey: ["/api/conversations"],
    staleTime: 5 * 60 * 1000, // 5 minutes
  });

  // Fetch messages for current conversation
  const { data: messages = [], isLoading } = useQuery<Message[]>({
    queryKey: ["/api/conversations", conversationId, "messages"],
    enabled: !!conversationId,
    staleTime: 30 * 1000, // 30 seconds
  });

  // Send message mutation
  const sendMessageMutation = useMutation({
    mutationFn: async (request: ChatRequest) => {
      const response = await apiRequest("POST", "/api/chat", request);
      return response.json() as Promise<ChatResponse>;
    },
    onMutate: (request) => {
      setIsTyping(true);
      
      // Optimistically add user message
      if (conversationId) {
        const userMessage: Message = {
          id: `temp-${Date.now()}`,
          conversationId,
          content: request.message,
          role: "user",
          sources: null,
          createdAt: new Date().toISOString(),
        };

        queryClient.setQueryData(
          ["/api/conversations", conversationId, "messages"],
          (old: Message[] = []) => [...old, userMessage]
        );
      }
    },
    onSuccess: (data) => {
      setIsTyping(false);
      
      // Add AI response
      const aiMessage: Message = {
        id: `ai-${Date.now()}`,
        conversationId: data.conversationId,
        content: data.message,
        role: "assistant",
        sources: data.sources || null,
        createdAt: new Date().toISOString(),
      };

      queryClient.setQueryData(
        ["/api/conversations", data.conversationId, "messages"],
        (old: Message[] = []) => [...old, aiMessage]
      );

      // Refresh conversations list
      queryClient.invalidateQueries({ queryKey: ["/api/conversations"] });
    },
    onError: (error) => {
      setIsTyping(false);
      toast({
        title: "Error",
        description: "Failed to send message. Please try again.",
        variant: "destructive",
      });
      console.error("Send message error:", error);
    },
  });

  const sendMessage = useCallback(async (message: string) => {
    if (!message.trim()) return;

    const request: ChatRequest = {
      message: message.trim(),
      conversationId,
    };

    await sendMessageMutation.mutateAsync(request);
  }, [conversationId, sendMessageMutation]);

  const createNewConversation = useCallback(() => {
    const newId = `conv-${Date.now()}`;
    return newId;
  }, []);

  const selectConversation = useCallback((id: string) => {
    // This will trigger refetch of messages
    queryClient.invalidateQueries({ queryKey: ["/api/conversations", id, "messages"] });
  }, [queryClient]);

  return {
    messages,
    conversations,
    isLoading: isLoading || sendMessageMutation.isPending,
    isTyping,
    sendMessage,
    createNewConversation,
    selectConversation,
  };
}
