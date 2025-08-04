import { useState } from "react";
import { ExternalLink, ChevronDown } from "lucide-react";
import { Button } from "@/components/ui/button";

interface Source {
  title: string;
  url: string;
  content: string;
}

interface SourceCitationProps {
  sources: Source[];
}

export default function SourceCitation({ sources }: SourceCitationProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  const toggleExpanded = () => {
    setIsExpanded(!isExpanded);
  };

  return (
    <div className="border-t border-gray-100 pt-3 mt-4">
      <Button
        variant="ghost"
        onClick={toggleExpanded}
        className="flex items-center space-x-2 text-sm text-enviro-blue hover:text-enviro-teal transition-colors p-0 h-auto"
      >
        <ExternalLink size={14} />
        <span>View Sources ({sources.length})</span>
        <ChevronDown
          size={14}
          className={`transform transition-transform ${isExpanded ? "rotate-180" : ""}`}
        />
      </Button>
      
      {isExpanded && (
        <div className="mt-3 space-y-2">
          {sources.map((source, index) => (
            <div key={index} className="bg-gray-50 rounded-lg p-3 text-sm">
              <p className="font-medium enviro-charcoal mb-1">{source.title}</p>
              <p className="text-gray-600 text-xs mb-2">{source.url}</p>
              {source.content && (
                <p className="text-gray-600 text-xs line-clamp-2">{source.content}</p>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
