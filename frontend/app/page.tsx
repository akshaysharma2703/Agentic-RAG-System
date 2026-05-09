"use client";

import { useState } from "react";
import UploadSection from "@/components/UploadSection";
import QuerySection from "@/components/QuerySection";
import ResultsSection from "@/components/ResultsSection";

interface QueryResult {
  summary: string;
  sources: Array<{
    type: string;
    content?: string;
    description?: string;
    score: number;
  }>;
  images: string[];
}

export default function Home() {
  const [uploadStatus, setUploadStatus] = useState<string>("");
  const [queryResult, setQueryResult] = useState<QueryResult | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        {/* Header */}
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold mb-4 bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
            Agentic RAG Pipeline
          </h1>
          <p className="text-gray-600 dark:text-gray-300 text-lg">
            Upload PDFs, extract insights, and query with AI-powered semantic
            search
          </p>
        </header>

        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          {/* Upload Section */}
          <UploadSection
            uploadStatus={uploadStatus}
            setUploadStatus={setUploadStatus}
            setIsLoading={setIsLoading}
          />

          {/* Query Section */}
          <QuerySection
            setQueryResult={setQueryResult}
            isLoading={isLoading}
            setIsLoading={setIsLoading}
          />
        </div>

        {/* Results Section */}
        {queryResult && <ResultsSection queryResult={queryResult} />}
      </div>
    </div>
  );
}
