export default function TypingIndicator() {
  return (
    <div className="flex space-x-3 animate-fade-in">
      <div className="w-8 h-8 enviro-gradient rounded-lg flex items-center justify-center flex-shrink-0">
        <span className="text-white text-sm">🤖</span>
      </div>
      <div className="flex-1">
        <div className="bg-white rounded-2xl rounded-tl-sm p-4 shadow-sm border border-gray-100 w-fit">
          <div className="flex space-x-1">
            <div className="w-2 h-2 bg-gray-400 rounded-full animate-typing"></div>
            <div className="w-2 h-2 bg-gray-400 rounded-full animate-typing" style={{ animationDelay: "0.2s" }}></div>
            <div className="w-2 h-2 bg-gray-400 rounded-full animate-typing" style={{ animationDelay: "0.4s" }}></div>
          </div>
        </div>
      </div>
    </div>
  );
}
