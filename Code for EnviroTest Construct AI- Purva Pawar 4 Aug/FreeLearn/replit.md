# EnviroTest Construct AI Chatbot

## Overview

This is a full-stack web application that creates an AI-powered chatbot specifically trained on the EnviroTest Construct website (https://envirotestconstruct.com). The system uses Retrieval-Augmented Generation (RAG) to provide intelligent responses about environmental testing services, procedures, and compliance requirements. The application features a modern React frontend with a sophisticated chat interface and a Node.js/Express backend that integrates with Python-based RAG services for content processing and vector search capabilities.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript using Vite as the build tool
- **UI Library**: Shadcn/ui components built on top of Radix UI primitives for accessibility
- **Styling**: Tailwind CSS with custom EnviroTest branding colors and design system
- **State Management**: TanStack Query (React Query) for server state management and caching
- **Routing**: Wouter for lightweight client-side routing
- **Form Handling**: React Hook Form with Zod validation for type-safe forms

The frontend follows a component-based architecture with dedicated chat components for message bubbles, typing indicators, and source citations. The design emphasizes a professional environmental testing theme with custom gradient backgrounds and company branding.

### Backend Architecture
- **Runtime**: Node.js with Express.js framework
- **Language**: TypeScript with ESM modules
- **API Design**: RESTful endpoints for conversations, messages, and chat functionality
- **Session Management**: In-memory storage with planned PostgreSQL migration
- **Development Tools**: TSX for TypeScript execution and hot reloading

The backend implements a layered architecture with separate services for RAG processing, web scraping, and vector operations. The server acts as a bridge between the React frontend and Python-based AI services.

### Data Storage Solutions
- **Current**: In-memory storage using Maps for development and testing
- **Planned**: PostgreSQL database with Drizzle ORM for production
- **Vector Storage**: FAISS (Facebook AI Similarity Search) for efficient similarity search
- **Schema**: Well-defined TypeScript interfaces with Zod validation schemas

The database schema includes tables for users, conversations, messages, and document chunks with proper relationships and indexing for optimal query performance.

### RAG (Retrieval-Augmented Generation) System
- **Web Scraping**: Python-based scraper using BeautifulSoup and requests
- **Text Processing**: Content chunking with overlap for context preservation
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2 model) for text vectorization
- **Vector Search**: FAISS for fast similarity search and retrieval
- **Integration**: Python services communicate with Node.js backend via child processes

The RAG system scrapes the EnviroTest website, processes content into searchable chunks, generates embeddings, and provides contextual responses based on similarity search results.

### Authentication and Authorization
- **Current**: Anonymous conversations without user authentication
- **Planned**: User registration and login system with session management
- **Security**: Environment-based configuration with secure defaults

### API Structure
- `GET /api/conversations` - Retrieve user conversations
- `GET /api/conversations/:id/messages` - Get messages for a conversation
- `POST /api/chat` - Send message and receive AI response

The API follows RESTful conventions with proper error handling, request validation, and response formatting.

## External Dependencies

### Core Technologies
- **Database**: Neon PostgreSQL (serverless) with connection pooling
- **ORM**: Drizzle ORM for type-safe database operations
- **AI/ML**: Sentence Transformers for text embeddings
- **Vector Search**: FAISS for similarity search operations

### Python Libraries
- **Web Scraping**: requests, BeautifulSoup4, lxml for content extraction
- **Machine Learning**: sentence-transformers, torch, transformers for AI processing
- **Vector Operations**: faiss-cpu, numpy, scikit-learn for mathematical operations
- **Text Processing**: nltk for natural language processing tasks

### Frontend Libraries
- **UI Components**: Extensive Radix UI component library for accessibility
- **Styling**: Tailwind CSS with PostCSS for processing
- **Charts**: Recharts for data visualization capabilities
- **Utilities**: clsx, tailwind-merge for conditional styling
- **Date Handling**: date-fns for date manipulation and formatting

### Development Tools
- **Build System**: Vite with React plugin and TypeScript support
- **Code Quality**: TypeScript for type safety and better developer experience
- **Development**: tsx for TypeScript execution, Replit integration plugins
- **Package Management**: npm with lockfile for dependency consistency

The application is designed to be deployment-ready with proper environment configuration, error handling, and scalable architecture patterns.