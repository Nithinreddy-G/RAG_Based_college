import React from 'react';
import { Plus, MessageSquare, Trash2, BookOpen, Shield, Settings, LayoutDashboard } from 'lucide-react';
import { useChatStore } from '../../store/chatStore';
import { useAuthStore } from '../../store/authStore';
import { Link, useNavigate, useLocation } from 'react-router-dom';

export const Sidebar = ({ isOpen, onClose }) => {
  const { conversations, currentConversationId, startNewConversation, loadConversation, deleteConversation } = useChatStore();
  const { user } = useAuthStore();
  const navigate = useNavigate();
  const location = useLocation();

  const handleNewChat = () => {
    startNewConversation();
    navigate('/chat');
    if (onClose) onClose();
  };

  const handleSelectConv = (id) => {
    loadConversation(id);
    navigate(`/chat/${id}`);
    if (onClose) onClose();
  };

  const handleDelete = (e, id) => {
    e.stopPropagation();
    if (window.confirm('Delete this conversation history?')) {
      deleteConversation(id);
    }
  };

  const isAdmin = user?.role === 'admin';

  return (
    <>
      {/* Mobile Backdrop */}
      {isOpen && (
        <div
          onClick={onClose}
          className="fixed inset-0 bg-black/60 backdrop-blur-sm z-30 md:hidden"
        />
      )}

      <aside
        className={`fixed md:static inset-y-0 left-0 z-30 w-72 bg-surface-900/95 md:bg-surface-900/50 border-r border-white/10 flex flex-col transition-transform duration-300 ease-in-out md:translate-x-0 ${
          isOpen ? 'translate-x-0' : '-translate-x-full'
        } pt-16 md:pt-0`}
      >
        {/* New Chat Action */}
        <div className="p-4 border-b border-white/5">
          <button
            onClick={handleNewChat}
            className="w-full flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white text-xs font-semibold shadow-lg shadow-brand-500/15 transition-all hover:scale-[1.02] active:scale-[0.98]"
          >
            <Plus className="w-4 h-4" />
            <span>New Conversation</span>
          </button>
        </div>

        {/* Conversation History List */}
        <div className="flex-1 overflow-y-auto p-3 space-y-1">
          <div className="px-2 py-1.5 text-[11px] font-semibold uppercase tracking-wider text-slate-400">
            Recent Conversations
          </div>

          {conversations.length === 0 ? (
            <div className="text-center py-8 px-4 text-xs text-slate-400">
              No conversations yet. Ask a question to start.
            </div>
          ) : (
            conversations.map((conv) => {
              const isSelected = currentConversationId === conv.id;
              return (
                <div
                  key={conv.id}
                  onClick={() => handleSelectConv(conv.id)}
                  className={`group relative flex items-center justify-between p-2.5 rounded-xl cursor-pointer text-xs transition-all ${
                    isSelected
                      ? 'bg-brand-500/15 text-brand-300 border border-brand-500/30 font-medium'
                      : 'text-slate-300 hover:bg-white/5 hover:text-white border border-transparent'
                  }`}
                >
                  <div className="flex items-center gap-2.5 min-w-0 pr-2">
                    <MessageSquare className={`w-3.5 h-3.5 shrink-0 ${isSelected ? 'text-brand-400' : 'text-slate-400'}`} />
                    <span className="truncate">{conv.title || 'Untitled Conversation'}</span>
                  </div>

                  <button
                    onClick={(e) => handleDelete(e, conv.id)}
                    className="opacity-0 group-hover:opacity-100 p-1 text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 rounded transition-all shrink-0"
                    title="Delete Conversation"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>
              );
            })
          )}
        </div>

        {/* Mobile quick links */}
        <div className="p-3 border-t border-white/5 space-y-1 md:hidden">
          <Link
            to="/dashboard"
            onClick={onClose}
            className="flex items-center gap-2.5 p-2 rounded-xl text-xs text-slate-300 hover:bg-white/5"
          >
            <LayoutDashboard className="w-4 h-4 text-brand-400" />
            <span>Dashboard</span>
          </Link>
          {isAdmin && (
            <Link
              to="/admin/documents"
              onClick={onClose}
              className="flex items-center gap-2.5 p-2 rounded-xl text-xs text-slate-300 hover:bg-white/5"
            >
              <Shield className="w-4 h-4 text-amber-400" />
              <span>Admin Documents</span>
            </Link>
          )}
          <Link
            to="/settings"
            onClick={onClose}
            className="flex items-center gap-2.5 p-2 rounded-xl text-xs text-slate-300 hover:bg-white/5"
          >
            <Settings className="w-4 h-4 text-slate-400" />
            <span>Settings</span>
          </Link>
        </div>
      </aside>
    </>
  );
};
