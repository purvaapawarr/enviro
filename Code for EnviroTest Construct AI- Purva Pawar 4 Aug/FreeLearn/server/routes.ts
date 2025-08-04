import type { Express } from "express";
import { createServer, type Server } from "http";
import { storage } from "./storage";
import { chatRequestSchema } from "@shared/schema";
import { ragService } from "./services/ragService";

export async function registerRoutes(app: Express): Promise<Server> {
  // Get conversations
  app.get("/api/conversations", async (req, res) => {
    try {
      const conversations = await storage.getConversations();
      res.json(conversations);
    } catch (error) {
      console.error("Error fetching conversations:", error);
      res.status(500).json({ message: "Failed to fetch conversations" });
    }
  });

  // Get messages for a conversation
  app.get("/api/conversations/:conversationId/messages", async (req, res) => {
    try {
      const { conversationId } = req.params;
      const messages = await storage.getMessages(conversationId);
      res.json(messages);
    } catch (error) {
      console.error("Error fetching messages:", error);
      res.status(500).json({ message: "Failed to fetch messages" });
    }
  });

  // Chat endpoint
  app.post("/api/chat", async (req, res) => {
    try {
      const { message, conversationId } = chatRequestSchema.parse(req.body);
      
      let currentConversationId = conversationId;
      
      // Create new conversation if none provided
      if (!currentConversationId) {
        const conversation = await storage.createConversation({
          title: message.slice(0, 50) + (message.length > 50 ? "..." : ""),
          userId: undefined, // Anonymous for now
        });
        currentConversationId = conversation.id;
      }

      // Save user message
      await storage.createMessage({
        conversationId: currentConversationId,
        content: message,
        role: "user",
        sources: null,
      });

      // Get AI response using RAG
      const response = await ragService.getResponse(message);
      
      // Save AI response
      await storage.createMessage({
        conversationId: currentConversationId,
        content: response.message,
        role: "assistant",
        sources: response.sources,
      });

      // Update conversation timestamp
      await storage.updateConversation(currentConversationId, {
        updatedAt: new Date(),
      });

      res.json({
        message: response.message,
        sources: response.sources,
        conversationId: currentConversationId,
      });
    } catch (error) {
      console.error("Error processing chat:", error);
      res.status(500).json({ message: "Failed to process chat message" });
    }
  });

  // Initialize vector database
  app.post("/api/initialize", async (req, res) => {
    try {
      await ragService.initialize();
      res.json({ message: "Vector database initialized successfully" });
    } catch (error) {
      console.error("Error initializing vector database:", error);
      res.status(500).json({ message: "Failed to initialize vector database" });
    }
  });

  const httpServer = createServer(app);
  return httpServer;
}
