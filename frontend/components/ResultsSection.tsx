"use client";

interface Source {
  type: string;
  content?: string;
  description?: string;
  score: number;
}

interface QueryResult {
  summary: string;
  sources: Source[];
  images: string[];
}

interface ResultsSectionProps {
  queryResult: QueryResult;
}

export default function ResultsSection({ queryResult }: ResultsSectionProps) {
  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl p-8 animate-fadeIn">
      <h2 className="text-2xl font-bold mb-6 text-gray-800 dark:text-white flex items-center gap-2">
        <span className="text-3xl">💡</span>
        Results
      </h2>

      {/* Summary */}
      <div className="mb-8">
        <h3 className="text-xl font-semibold mb-4 text-gray-700 dark:text-gray-200">
          AI Summary
        </h3>
        <div className="bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 p-6 rounded-xl border-l-4 border-blue-500">
          <p className="text-gray-800 dark:text-gray-200 leading-relaxed whitespace-pre-wrap">
            {queryResult.summary}
          </p>
        </div>
      </div>

      {/* Images */}
      {queryResult.images && queryResult.images.length > 0 && (
        <div className="mb-8">
          <h3 className="text-xl font-semibold mb-4 text-gray-700 dark:text-gray-200">
            Related Images, Charts & Tables ({queryResult.images.length})
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {queryResult.images.map((image, idx) => (
              <div
                key={idx}
                className="border-2 border-gray-200 dark:border-gray-600 rounded-xl overflow-hidden hover:border-blue-500 dark:hover:border-blue-400 transition-colors shadow-md hover:shadow-lg"
              >
                <img
                  src={`data:image/jpeg;base64,${image}`}
                  alt={`Result ${idx + 1}`}
                  className="w-full h-auto"
                />
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Sources */}
      {queryResult.sources && queryResult.sources.length > 0 && (
        <div>
          <h3 className="text-xl font-semibold mb-4 text-gray-700 dark:text-gray-200">
            Sources ({queryResult.sources.length})
          </h3>
          <div className="space-y-4">
            {queryResult.sources.map((source, idx) => (
              <div
                key={idx}
                className="bg-gray-50 dark:bg-gray-700 p-4 rounded-xl border border-gray-200 dark:border-gray-600"
              >
                <div className="flex items-center justify-between mb-2">
                  <span className="font-semibold text-gray-700 dark:text-gray-200">
                    {source.type === "text" ? "📝 Text" : "🖼️ Image"}
                  </span>
                  <span className="text-sm text-gray-500 dark:text-gray-400">
                    Score: {(source.score * 100).toFixed(1)}%
                  </span>
                </div>
                <p className="text-gray-600 dark:text-gray-300 text-sm">
                  {source.content || source.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
