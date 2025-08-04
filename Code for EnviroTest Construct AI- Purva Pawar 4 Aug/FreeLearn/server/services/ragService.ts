import { spawn } from "child_process";
import path from "path";

interface RAGResponse {
  message: string;
  sources?: Array<{
    title: string;
    url: string;
    content: string;
  }>;
}

class RAGService {
  private pythonPath: string;

  constructor() {
    this.pythonPath = path.resolve(process.cwd(), "python");
  }

  async initialize(): Promise<void> {
    return new Promise((resolve, reject) => {
      const process = spawn("python3", [path.join(this.pythonPath, "efficient_rag.py"), "initialize"], {
        stdio: ["pipe", "pipe", "pipe"],
      });

      let output = "";
      let error = "";

      process.stdout.on("data", (data) => {
        output += data.toString();
      });

      process.stderr.on("data", (data) => {
        error += data.toString();
      });

      process.on("close", (code) => {
        if (code === 0) {
          console.log("Efficient RAG service initialized:", output);
          resolve();
        } else {
          console.error("RAG service initialization failed:", error);
          reject(new Error(`RAG service failed with code ${code}: ${error}`));
        }
      });
    });
  }

  async getResponse(query: string): Promise<RAGResponse> {
    return new Promise((resolve, reject) => {
      const process = spawn("python3", [path.join(this.pythonPath, "efficient_rag.py"), "query"], {
        stdio: ["pipe", "pipe", "pipe"],
      });

      let output = "";
      let error = "";

      process.stdout.on("data", (data) => {
        output += data.toString();
      });

      process.stderr.on("data", (data) => {
        error += data.toString();
      });

      process.on("close", (code) => {
        if (code === 0) {
          try {
            const response = JSON.parse(output);
            resolve(response);
          } catch (parseError) {
            reject(new Error(`Failed to parse response: ${parseError}`));
          }
        } else {
          console.error("Efficient RAG service query failed:", error);
          // Fallback response
          resolve({
            message: "I'm sorry, but I'm currently unable to process your request. Please try again later or contact support for assistance.",
            sources: [],
          });
        }
      });

      // Send query to Python process
      process.stdin.write(JSON.stringify({ query }));
      process.stdin.end();
    });
  }
}

export const ragService = new RAGService();
