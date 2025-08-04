import { spawn } from "child_process";
import path from "path";

export interface VectorSearchResult {
  content: string;
  title: string;
  url: string;
  score: number;
}

class VectorService {
  private pythonPath: string;

  constructor() {
    this.pythonPath = path.resolve(process.cwd(), "python");
  }

  async searchSimilar(query: string, topK: number = 5): Promise<VectorSearchResult[]> {
    return new Promise((resolve, reject) => {
      const process = spawn("python3", [path.join(this.pythonPath, "vector_store.py"), "search"], {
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
            const results = JSON.parse(output);
            resolve(results);
          } catch (parseError) {
            reject(new Error(`Failed to parse search results: ${parseError}`));
          }
        } else {
          reject(new Error(`Vector search failed with code ${code}: ${error}`));
        }
      });

      // Send search query
      process.stdin.write(JSON.stringify({ query, topK }));
      process.stdin.end();
    });
  }

  async addDocuments(documents: Array<{ content: string; title: string; url: string; metadata?: any }>): Promise<void> {
    return new Promise((resolve, reject) => {
      const process = spawn("python3", [path.join(this.pythonPath, "vector_store.py"), "add"], {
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
          resolve();
        } else {
          reject(new Error(`Vector store add failed with code ${code}: ${error}`));
        }
      });

      // Send documents
      process.stdin.write(JSON.stringify({ documents }));
      process.stdin.end();
    });
  }
}

export const vectorService = new VectorService();
