import React, { useState } from 'react';
import {
  FileText,
  RefreshCw,
  Trash2,
  Edit2,
  CheckCircle2,
  AlertTriangle,
  Clock,
  Search,
  Eye,
  X,
  Layers,
  Building2,
  Tag
} from 'lucide-react';
import { documentApi } from '../../services/api';
import { LoadingSpinner } from '../LoadingSpinner/LoadingSpinner';

export const DocumentTable = ({ documents, onRefresh, isLoading }) => {
  const [search, setSearch] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [selectedStatus, setSelectedStatus] = useState('All');
  const [reprocessingId, setReprocessingId] = useState(null);
  const [selectedDocForDetail, setSelectedDocForDetail] = useState(null);
  const [docDetailLoading, setDocDetailLoading] = useState(false);
  const [editDoc, setEditDoc] = useState(null);
  const [editCategory, setEditCategory] = useState('');
  const [editDepartment, setEditDepartment] = useState('');
  const [editVersion, setEditVersion] = useState('');

  const handleReprocess = async (id) => {
    setReprocessingId(id);
    try {
      await documentApi.reprocessDocument(id);
      onRefresh();
    } catch (err) {
      alert('Failed to reprocess document');
    } finally {
      setReprocessingId(null);
    }
  };

  const handleDelete = async (id, name) => {
    if (window.confirm(`Are you sure you want to delete "${name}" from the college knowledge base and ChromaDB?`)) {
      try {
        await documentApi.deleteDocument(id);
        onRefresh();
      } catch (err) {
        alert('Failed to delete document');
      }
    }
  };

  const handleViewDetail = async (id) => {
    setDocDetailLoading(true);
    try {
      const res = await documentApi.getDocument(id);
      setSelectedDocForDetail(res.data);
    } catch (err) {
      alert('Failed to load document chunks');
    } finally {
      setDocDetailLoading(false);
    }
  };

  const handleOpenEdit = (doc) => {
    setEditDoc(doc);
    setEditCategory(doc.category);
    setEditDepartment(doc.department);
    setEditVersion(doc.version);
  };

  const handleSaveEdit = async (e) => {
    e.preventDefault();
    if (!editDoc) return;
    try {
      await documentApi.updateDocument(editDoc.id, {
        category: editCategory,
        department: editDepartment,
        version: editVersion,
      });
      setEditDoc(null);
      onRefresh();
    } catch (err) {
      alert('Failed to update document metadata');
    }
  };

  const filteredDocs = documents.filter((doc) => {
    const matchesSearch =
      doc.originalName.toLowerCase().includes(search.toLowerCase()) ||
      doc.category.toLowerCase().includes(search.toLowerCase()) ||
      doc.department.toLowerCase().includes(search.toLowerCase());
    const matchesCategory = selectedCategory === 'All' || doc.category === selectedCategory;
    const matchesStatus = selectedStatus === 'All' || doc.processingStatus === selectedStatus;
    return matchesSearch && matchesCategory && matchesStatus;
  });

  const categories = ['All', ...new Set(documents.map((d) => d.category))];

  return (
    <div className="space-y-4">
      {/* Search and Filters Strip */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-3 bg-surface-900/60 p-3.5 rounded-2xl border border-white/5">
        <div className="relative w-full sm:w-80">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search documents by name, category..."
            className="w-full pl-9 pr-3 py-2 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-200 placeholder-slate-500 focus:outline-none focus:border-brand-500"
          />
        </div>

        <div className="flex items-center gap-2 w-full sm:w-auto">
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="px-3 py-2 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-200 focus:outline-none focus:border-brand-500"
          >
            {categories.map((c) => (
              <option key={c} value={c} className="bg-surface-900">
                {c === 'All' ? 'All Categories' : c}
              </option>
            ))}
          </select>

          <select
            value={selectedStatus}
            onChange={(e) => setSelectedStatus(e.target.value)}
            className="px-3 py-2 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-200 focus:outline-none focus:border-brand-500"
          >
            <option value="All" className="bg-surface-900">All Statuses</option>
            <option value="PROCESSED" className="bg-surface-900">Processed</option>
            <option value="PROCESSING" className="bg-surface-900">Processing</option>
            <option value="FAILED" className="bg-surface-900">Failed</option>
          </select>
        </div>
      </div>

      {/* Documents Table */}
      <div className="rounded-2xl border border-white/10 bg-surface-900/40 backdrop-blur-md overflow-hidden">
        {isLoading ? (
          <div className="py-12">
            <LoadingSpinner size="md" text="Loading knowledge base documents..." />
          </div>
        ) : filteredDocs.length === 0 ? (
          <div className="py-12 text-center text-xs text-slate-400">
            No documents found matching the filter criteria.
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="bg-surface-950/60 text-slate-400 border-b border-white/5 uppercase tracking-wider text-[10px]">
                <tr>
                  <th className="p-3.5 pl-4 font-semibold">Document</th>
                  <th className="p-3.5 font-semibold">Category</th>
                  <th className="p-3.5 font-semibold">Department</th>
                  <th className="p-3.5 font-semibold">Version</th>
                  <th className="p-3.5 font-semibold">Chunks</th>
                  <th className="p-3.5 font-semibold">Status</th>
                  <th className="p-3.5 font-semibold text-right pr-4">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5 text-slate-200">
                {filteredDocs.map((doc) => (
                  <tr key={doc.id} className="hover:bg-white/[0.02] transition-colors">
                    <td className="p-3.5 pl-4 font-medium">
                      <div className="flex items-center gap-2.5">
                        <div className="w-8 h-8 rounded-lg bg-brand-500/10 border border-brand-500/20 flex items-center justify-center text-brand-400 shrink-0">
                          <FileText className="w-4 h-4" />
                        </div>
                        <div className="min-w-0">
                          <p className="font-semibold text-slate-100 truncate max-w-xs">
                            {doc.originalName}
                          </p>
                          <p className="text-[10px] text-slate-400">
                            {(doc.fileSize / 1024).toFixed(1)} KB • {new Date(doc.createdAt).toLocaleDateString()}
                          </p>
                        </div>
                      </div>
                    </td>
                    <td className="p-3.5">
                      <span className="px-2 py-0.5 rounded-full bg-brand-500/10 border border-brand-500/20 text-brand-300 text-[11px] font-medium">
                        {doc.category}
                      </span>
                    </td>
                    <td className="p-3.5 text-slate-300 text-[11px]">
                      {doc.department}
                    </td>
                    <td className="p-3.5 font-mono text-[11px] text-slate-400">
                      v{doc.version}
                    </td>
                    <td className="p-3.5 font-mono text-[11px] text-brand-400">
                      {doc.chunkCount} chunks
                    </td>
                    <td className="p-3.5">
                      {doc.processingStatus === 'PROCESSED' && (
                        <span className="flex items-center gap-1.5 text-emerald-400 font-medium text-[11px]">
                          <CheckCircle2 className="w-3.5 h-3.5" /> Processed
                        </span>
                      )}
                      {doc.processingStatus === 'PROCESSING' && (
                        <span className="flex items-center gap-1.5 text-amber-400 font-medium text-[11px]">
                          <Clock className="w-3.5 h-3.5 animate-spin" /> Processing
                        </span>
                      )}
                      {doc.processingStatus === 'FAILED' && (
                        <span className="flex items-center gap-1.5 text-rose-400 font-medium text-[11px]" title={doc.errorMessage || 'Failed'}>
                          <AlertTriangle className="w-3.5 h-3.5" /> Failed
                        </span>
                      )}
                    </td>
                    <td className="p-3.5 pr-4 text-right">
                      <div className="flex items-center justify-end gap-1.5">
                        <button
                          onClick={() => handleViewDetail(doc.id)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-slate-200 hover:bg-white/5 transition-colors"
                          title="View Extracted Chunks"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleOpenEdit(doc)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-brand-300 hover:bg-brand-500/10 transition-colors"
                          title="Edit Metadata"
                        >
                          <Edit2 className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleReprocess(doc.id)}
                          disabled={reprocessingId === doc.id}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-amber-300 hover:bg-amber-500/10 transition-colors"
                          title="Re-index Document into ChromaDB"
                        >
                          <RefreshCw className={`w-4 h-4 ${reprocessingId === doc.id ? 'animate-spin text-amber-400' : ''}`} />
                        </button>
                        <button
                          onClick={() => handleDelete(doc.id, doc.originalName)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 transition-colors"
                          title="Delete Document"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Chunks Inspector Modal */}
      {selectedDocForDetail && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-3xl bg-surface-900 border border-white/10 rounded-2xl shadow-2xl flex flex-col max-h-[85vh] animate-slide-up">
            <div className="p-5 border-b border-white/5 flex items-center justify-between">
              <div>
                <h3 className="text-base font-semibold text-slate-100 flex items-center gap-2">
                  <Layers className="w-4 h-4 text-brand-400" />
                  <span>{selectedDocForDetail.originalName}</span>
                </h3>
                <p className="text-xs text-slate-400 mt-0.5">
                  {selectedDocForDetail.chunks?.length || 0} Chunks Indexed in ChromaDB • Category: {selectedDocForDetail.category}
                </p>
              </div>
              <button
                onClick={() => setSelectedDocForDetail(null)}
                className="p-1 rounded-lg text-slate-400 hover:text-slate-200 hover:bg-white/5"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            <div className="flex-1 overflow-y-auto p-5 space-y-3">
              {selectedDocForDetail.chunks?.length === 0 ? (
                <p className="text-xs text-slate-400">No chunks found for this document.</p>
              ) : (
                selectedDocForDetail.chunks?.map((chunk, idx) => (
                  <div key={chunk.id || idx} className="p-3.5 rounded-xl bg-surface-950/70 border border-white/5 space-y-2">
                    <div className="flex items-center justify-between text-[11px] text-slate-400 border-b border-white/5 pb-2">
                      <span className="font-semibold text-brand-300">Chunk #{chunk.chunkIndex + 1}</span>
                      <span>Page {chunk.pageNumber}</span>
                    </div>
                    <p className="text-xs text-slate-300 font-mono whitespace-pre-wrap leading-relaxed">
                      {chunk.content}
                    </p>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>
      )}

      {/* Edit Metadata Modal */}
      {editDoc && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-md bg-surface-900 border border-white/10 rounded-2xl shadow-2xl p-5 animate-slide-up">
            <h3 className="text-base font-semibold text-slate-100 mb-4">
              Edit Metadata: {editDoc.originalName}
            </h3>
            <form onSubmit={handleSaveEdit} className="space-y-3">
              <div>
                <label className="block text-xs font-medium text-slate-300 mb-1">Category</label>
                <input
                  type="text"
                  value={editCategory}
                  onChange={(e) => setEditCategory(e.target.value)}
                  className="w-full px-3 py-2 text-xs rounded-xl bg-surface-950 border border-white/10 text-slate-200 focus:border-brand-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="block text-xs font-medium text-slate-300 mb-1">Department</label>
                <input
                  type="text"
                  value={editDepartment}
                  onChange={(e) => setEditDepartment(e.target.value)}
                  className="w-full px-3 py-2 text-xs rounded-xl bg-surface-950 border border-white/10 text-slate-200 focus:border-brand-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="block text-xs font-medium text-slate-300 mb-1">Version</label>
                <input
                  type="text"
                  value={editVersion}
                  onChange={(e) => setEditVersion(e.target.value)}
                  className="w-full px-3 py-2 text-xs rounded-xl bg-surface-950 border border-white/10 text-slate-200 focus:border-brand-500 focus:outline-none"
                />
              </div>
              <div className="flex items-center justify-end gap-2 pt-3">
                <button
                  type="button"
                  onClick={() => setEditDoc(null)}
                  className="px-3 py-1.5 rounded-xl text-xs text-slate-400 hover:text-slate-200"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-4 py-1.5 rounded-xl text-xs font-semibold bg-brand-600 hover:bg-brand-500 text-white shadow-md"
                >
                  Save & Reprocess
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
