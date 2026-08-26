import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  FileText,
  CheckCircle2,
  Clock,
  AlertTriangle,
  Layers,
  Users,
  MessageSquare,
  Upload,
  ArrowRight,
  Shield,
  RefreshCw,
  FolderOpen
} from 'lucide-react';
import { adminApi } from '../../services/api';
import { LoadingSpinner } from '../../components/LoadingSpinner/LoadingSpinner';
import { DocumentUploadModal } from '../../components/DocumentUpload/DocumentUploadModal';

export const AdminDashboard = () => {
  const [stats, setStats] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isUploadModalOpen, setIsUploadModalOpen] = useState(false);

  const fetchStats = async () => {
    setIsLoading(true);
    try {
      const res = await adminApi.getDashboardStats();
      setStats(res.data);
    } catch (err) {
      console.error('Failed to fetch admin stats', err);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchStats();
  }, []);

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-8 animate-fade-in">
      {/* Top Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-500/10 border border-amber-500/20 text-amber-300 text-xs font-semibold mb-2">
            <Shield className="w-3.5 h-3.5" />
            <span>Administrative Console</span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white">
            Knowledge Base & System Metrics
          </h1>
          <p className="text-xs text-slate-400 mt-1">
            Monitor ingested college documents, ChromaDB vector indexing status, and student usage.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={fetchStats}
            className="p-2.5 rounded-xl bg-surface-900 border border-white/10 text-slate-300 hover:text-white hover:bg-surface-800 transition-colors"
            title="Refresh Metrics"
          >
            <RefreshCw className={`w-4 h-4 ${isLoading ? 'animate-spin' : ''}`} />
          </button>

          <button
            onClick={() => setIsUploadModalOpen(true)}
            className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 text-slate-950 font-bold text-xs shadow-lg shadow-amber-500/20 transition-all"
          >
            <Upload className="w-4 h-4" />
            <span>Upload Document</span>
          </button>
        </div>
      </div>

      {isLoading ? (
        <div className="py-16">
          <LoadingSpinner size="lg" text="Loading administrative dashboard metrics..." />
        </div>
      ) : (
        <>
          {/* Main Stat Cards */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            {/* Total Documents */}
            <div className="p-5 rounded-2xl bg-surface-900/60 border border-white/10 space-y-2">
              <div className="flex items-center justify-between text-slate-400">
                <span className="text-xs font-medium">Total Documents</span>
                <FileText className="w-4 h-4 text-brand-400" />
              </div>
              <div className="text-2xl sm:text-3xl font-extrabold text-white">
                {stats?.totalDocuments || 0}
              </div>
              <p className="text-[11px] text-slate-400">In college knowledge base</p>
            </div>

            {/* Processed in ChromaDB */}
            <div className="p-5 rounded-2xl bg-surface-900/60 border border-white/10 space-y-2">
              <div className="flex items-center justify-between text-slate-400">
                <span className="text-xs font-medium">Processed</span>
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              </div>
              <div className="text-2xl sm:text-3xl font-extrabold text-emerald-400">
                {stats?.processedDocuments || 0}
              </div>
              <p className="text-[11px] text-slate-400">{stats?.totalChunks || 0} vector chunks indexed</p>
            </div>

            {/* Processing / In-Queue */}
            <div className="p-5 rounded-2xl bg-surface-900/60 border border-white/10 space-y-2">
              <div className="flex items-center justify-between text-slate-400">
                <span className="text-xs font-medium">Processing / Pending</span>
                <Clock className="w-4 h-4 text-amber-400" />
              </div>
              <div className="text-2xl sm:text-3xl font-extrabold text-amber-400">
                {stats?.processingDocuments || 0}
              </div>
              <p className="text-[11px] text-slate-400">Chunking and embedding</p>
            </div>

            {/* Failed Documents */}
            <div className="p-5 rounded-2xl bg-surface-900/60 border border-white/10 space-y-2">
              <div className="flex items-center justify-between text-slate-400">
                <span className="text-xs font-medium">Failed</span>
                <AlertTriangle className="w-4 h-4 text-rose-400" />
              </div>
              <div className="text-2xl sm:text-3xl font-extrabold text-rose-400">
                {stats?.failedDocuments || 0}
              </div>
              <p className="text-[11px] text-slate-400">Extraction errors</p>
            </div>
          </div>

          {/* Student Engagement & Usage */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-5 rounded-2xl bg-surface-900/40 border border-white/10 flex items-center justify-between">
              <div>
                <span className="text-xs text-slate-400 font-medium">Registered Students</span>
                <p className="text-2xl font-bold text-white mt-1">{stats?.totalStudents || 0}</p>
              </div>
              <div className="w-10 h-10 rounded-xl bg-brand-500/10 text-brand-400 flex items-center justify-center">
                <Users className="w-5 h-5" />
              </div>
            </div>

            <div className="p-5 rounded-2xl bg-surface-900/40 border border-white/10 flex items-center justify-between">
              <div>
                <span className="text-xs text-slate-400 font-medium">Active Conversations</span>
                <p className="text-2xl font-bold text-white mt-1">{stats?.totalConversations || 0}</p>
              </div>
              <div className="w-10 h-10 rounded-xl bg-indigo-500/10 text-indigo-400 flex items-center justify-center">
                <MessageSquare className="w-5 h-5" />
              </div>
            </div>

            <div className="p-5 rounded-2xl bg-surface-900/40 border border-white/10 flex items-center justify-between">
              <div>
                <span className="text-xs text-slate-400 font-medium">Total Q&A Messages</span>
                <p className="text-2xl font-bold text-white mt-1">{stats?.totalMessages || 0}</p>
              </div>
              <div className="w-10 h-10 rounded-xl bg-emerald-500/10 text-emerald-400 flex items-center justify-center">
                <Layers className="w-5 h-5" />
              </div>
            </div>
          </div>

          {/* Category Distribution */}
          <div className="rounded-2xl bg-surface-900/40 border border-white/10 p-6 space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <FolderOpen className="w-4 h-4 text-amber-400" />
                <span>Knowledge Base Distribution by Category</span>
              </h3>
              <Link
                to="/admin/documents"
                className="text-xs font-semibold text-brand-400 hover:text-brand-300 flex items-center gap-1"
              >
                <span>Manage All Documents</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
              {stats?.categoryCounts && Object.keys(stats.categoryCounts).length > 0 ? (
                Object.entries(stats.categoryCounts).map(([cat, count]) => (
                  <div key={cat} className="p-3.5 rounded-xl bg-surface-950/60 border border-white/5 space-y-1">
                    <span className="text-[11px] text-slate-400 truncate block">{cat}</span>
                    <p className="text-lg font-bold text-slate-100">{count} docs</p>
                  </div>
                ))
              ) : (
                <p className="text-xs text-slate-400 col-span-full">No category distribution data available.</p>
              )}
            </div>
          </div>
        </>
      )}

      {/* Upload Modal */}
      <DocumentUploadModal
        isOpen={isUploadModalOpen}
        onClose={() => setIsUploadModalOpen(false)}
        onUploaded={fetchStats}
      />
    </div>
  );
};
