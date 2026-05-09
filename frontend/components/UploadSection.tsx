"use client";

import { useState } from "react";

interface UploadSectionProps {
  uploadStatus: string;
  setUploadStatus: (status: string) => void;
  setIsLoading: (loading: boolean) => void;
}

export default function UploadSection({
  uploadStatus,
  setUploadStatus,
  setIsLoading,
}: UploadSectionProps) {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setUploadStatus("");
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setUploadStatus("Please select a PDF file");
      return;
    }

    setUploading(true);
    setIsLoading(true);
    setUploadStatus("Uploading and processing PDF...");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://localhost:8000/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        setUploadStatus(
          `✅ Success! Processed ${data.chunks} text chunks and ${data.images} images`,
        );
        setFile(null);
      } else {
        setUploadStatus(`❌ Error: ${data.detail}`);
      }
    } catch (error) {
      setUploadStatus(
        `❌ Error: ${error instanceof Error ? error.message : "Failed to upload"}`,
      );
    } finally {
      setUploading(false);
      setIsLoading(false);
    }
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold mb-6 text-gray-800 dark:text-white flex items-center gap-2">
        <span className="text-3xl">📄</span>
        Upload PDF
      </h2>

      <div className="space-y-4">
        <div className="border-2 border-dashed border-gray-300 dark:border-gray-600 rounded-xl p-8 text-center hover:border-blue-500 dark:hover:border-blue-400 transition-colors">
          <input
            type="file"
            accept=".pdf"
            onChange={handleFileChange}
            className="hidden"
            id="file-upload"
            disabled={uploading}
          />
          <label
            htmlFor="file-upload"
            className="cursor-pointer flex flex-col items-center gap-2"
          >
            <div className="text-5xl">📎</div>
            <div className="text-gray-700 dark:text-gray-300">
              {file ? file.name : "Click to select PDF file"}
            </div>
            <div className="text-sm text-gray-500 dark:text-gray-400">
              Max size: 50MB
            </div>
          </label>
        </div>

        <button
          onClick={handleUpload}
          disabled={!file || uploading}
          className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white font-semibold py-3 px-6 rounded-xl transition-all disabled:opacity-50 disabled:cursor-not-allowed shadow-lg hover:shadow-xl"
        >
          {uploading ? (
            <span className="flex items-center justify-center gap-2">
              <div className="w-5 h-5 border-3 border-white border-t-transparent rounded-full animate-spin"></div>
              Processing...
            </span>
          ) : (
            "Upload & Process"
          )}
        </button>

        {uploadStatus && (
          <div
            className={`p-4 rounded-lg ${
              uploadStatus.includes("✅")
                ? "bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200"
                : "bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200"
            }`}
          >
            {uploadStatus}
          </div>
        )}
      </div>
    </div>
  );
}
