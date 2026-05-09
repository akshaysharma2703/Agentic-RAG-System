"use client";

import { useState } from "react";

interface QuerySectionProps {
  setQueryResult: (result: any) => void;
  isLoading: boolean;
  setIsLoading: (loading: boolean) => void;
}

export default function QuerySection({
  setQueryResult,
  isLoading,
  setIsLoading,
}: QuerySectionProps) {
  const [query, setQuery] = useState("");
  const [querying, setQuerying] = useState(false);

  const handleQuery = async () => {
    if (!query.trim()) {
      return;
    }

    setQuerying(true);
    setIsLoading(true);
    setQueryResult(null);

    try {
      const response = await fetch("http://localhost:8000/query", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query }),
      });

      const data = await response.json();

      if (response.ok) {
        setQueryResult(data);
      } else {
        setQueryResult({
          summary: `Error: ${data.detail}`,
          sources: [],
          images: [],
        });
      }
    } catch (error) {
      setQueryResult({
        summary: `Error: ${error instanceof Error ? error.message : "Failed to query"}`,
        sources: [],
        images: [],
      });
    } finally {
      setQuerying(false);
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleQuery();
    }
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold mb-6 text-gray-800 dark:text-white flex items-center gap-2">
        <span className="text-3xl">🔍</span>
        Query Documents
      </h2>

      <div className="space-y-4">
        <textarea
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Ask a question about your uploaded PDFs..."
          className="w-full h-32 p-4 border-2 border-gray-300 dark:border-gray-600 rounded-xl focus:outline-none focus:border-blue-500 dark:focus:border-blue-400 transition-colors bg-gray-50 dark:bg-gray-700 text-gray-900 dark:text-white resize-none"
          disabled={querying}
        />

        <button
          onClick={handleQuery}
          disabled={!query.trim() || querying}
          className="w-full bg-gradient-to-r from-green-600 to-teal-600 hover:from-green-700 hover:to-teal-700 text-white font-semibold py-3 px-6 rounded-xl transition-all disabled:opacity-50 disabled:cursor-not-allowed shadow-lg hover:shadow-xl"
        >
          {querying ? (
            <span className="flex items-center justify-center gap-2">
              <div className="w-5 h-5 border-3 border-white border-t-transparent rounded-full animate-spin"></div>
              Searching...
            </span>
          ) : (
            "Search"
          )}
        </button>

        <div className="text-sm text-gray-500 dark:text-gray-400 text-center">
          Press Enter to search, Shift+Enter for new line
        </div>
      </div>
    </div>
  );
}
