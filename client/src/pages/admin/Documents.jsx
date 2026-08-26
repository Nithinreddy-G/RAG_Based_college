import React, { useState, useEffect } from 'react';
import { FileText, Upload, RefreshCw, Shield } from 'lucide-react';
import { adminApi } from '../../services/api';
import { DocumentTable } from '../../components/DocumentList/DocumentTable';
import { DocumentUploadModal } from '../../components/DocumentUpload/DocumentUploadModal';

export const AdminDocuments = () => {
  const [documents, setDocuments] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isUploadModalOpen, setIsUploadModalOpen] = useState(false);

  const fetchDocuments = async () => {
    setIsLoading(true);
    try {
      const res = await adminApi.getAdminDocuments();
      setDocuments(res.data);
    } catch (err) {
      console.error('Failed to fetch admin documents', err);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-500/10 border border-amber-500/20 text-amber-300 text-xs font-semibold mb-2">
            <Shield className="w-3.5 h-3.5" />
            <span>Document Repository Management</span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white">
            College Knowledge Base Documents
          </h1>
          <p className="text-xs text-slate-400 mt-1">
            Upload new policies, monitor automated chunking & ChromaDB embeddings, or re-index existing files.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={fetchDocuments}
            className="p-2.5 rounded-xl bg-surface-900 border border-white/10 text-slate-300 hover:text-white hover:bg-surface-800 transition-colors"
            title="Refresh Table"
          >
            <RefreshCw className={`w-4 h-4 ${isLoading ? 'animate-spin' : ''}`} />
          </button>

          <button
            onClick={() => setIsUploadModalOpen(true)}
            className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-semibold text-xs shadow-lg shadow-brand-500/20 transition-all"
          >
            <Upload className="w-4 h-4" />
            <span>Upload New Document</span>
          </button>
        </div>
      </div>

      {/* Document Table */}
      <DocumentTable
        documents={documents}
        onRefresh={fetchDocuments}
        isLoading={isLoading}
      />

      {/* Upload Modal */}
      <DocumentUploadModal
        isOpen={isUploadModalOpen}
        onClose={() => setIsUploadModalOpen(false)}
        onUploaded={fetchDocuments}
      />
    </div>
  );
};
