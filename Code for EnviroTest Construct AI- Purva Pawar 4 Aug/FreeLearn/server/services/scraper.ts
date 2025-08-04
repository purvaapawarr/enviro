import { spawn } from "child_process";
import path from "path";

export interface ScrapedContent {
  url: string;
  title: string;
  content: string;
  metadata: Record<string, any>;
}

class ScraperService {
  private pythonPath: string;

  constructor() {
    this.pythonPath = path.resolve(process.cwd(), "python");
  }

  async scrapeWebsite(url: string): Promise<ScrapedContent[]> {
    return new Promise((resolve, reject) => {
      const process = spawn("python3", [path.join(this.pythonPath, "scraper.py"), url], {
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
            const content = JSON.parse(output);
            resolve(content);
          } catch (parseError) {
            reject(new Error(`Failed to parse scraped content: ${parseError}`));
          }
        } else {
          reject(new Error(`Scraper failed with code ${code}: ${error}`));
        }
      });
    });
  }
}

export const scraperService = new ScraperService();
