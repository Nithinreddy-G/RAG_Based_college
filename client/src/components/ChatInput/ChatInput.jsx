import React, { useState, useRef, useEffect } from 'react';
import { Send, Sparkles, Filter, X } from 'lucide-react';
import { useChatStore } from '../../store/chatStore';

const CATEGORIES = [
  'All',
  'Admissions',
  'Fees',
  'Courses',
  'Examinations',
  'Hostel',
  'Library',
  'Placements',
  'Scholarships',
  'Policies',
  'Events'
];

export const ChatInput = ({ onSend, isSending, initialValue = '' }) => {
  const [text, setText] = useState(initialValue);
  const [showFilter, setShowFilter] = useState(false);
  const textareaRef = useRef(null);

  const { selectedCategoryFilter, setCategoryFilter } = useChatStore();

  useEffect(() => {
    if (initialValue) {
      setText(initialValue);
    }
  }, [initialValue]);

  const handleSubmit = (e) => {
    if (e) e.preventDefault();
    if (!text.trim() || isSending) return;
    onSend(text.trim());
    setText('');
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  const handleInput = (e) => {
    setText(e.target.value);
    e.target.style.height = 'auto';
    e.target.style.height = `${Math.min(e.target.scrollHeight, 140)}px`;
  };

  return (
    <div className="w-full max-w-4xl mx-auto">
      {/* Category filter strip */}
      {showFilter && (
        <div className="flex items-center gap-1.5 overflow-x-auto pb-2 mb-2 no-scrollbar animate-fade-in">
          <span className="text-[11px] font-medium text-slate-400 shrink-0 flex items-center gap-1 mr-1">
            <Filter className="w-3 h-3 text-brand-400" /> Filter:
          </span>
          {CATEGORIES.map((cat) => {
            const isSelected = (selectedCategoryFilter === '' && cat === 'All') || selectedCategoryFilter === cat;
            return (
              <button
                key={cat}
                type="button"
                onClick={() => setCategoryFilter(cat === 'All' ? '' : cat)}
                className={`px-2.5 py-1 rounded-full text-[11px] font-medium transition-all shrink-0 ${
                  isSelected
                    ? 'bg-brand-500 text-white shadow-sm shadow-brand-500/20'
                    : 'bg-surface-900/90 text-slate-400 hover:text-slate-200 hover:bg-surface-800 border border-white/5'
                }`}
              >
                {cat}
              </button>
            );
          })}
        </div>
      )}

      {/* Main input card */}
      <form
        onSubmit={handleSubmit}
        className="relative flex flex-col rounded-2xl bg-surface-900/90 border border-white/10 shadow-2xl backdrop-blur-xl focus-within:border-brand-500/60 focus-within:ring-2 focus-within:ring-brand-500/20 transition-all"
      >
        <div className="flex items-center px-4 pt-3 pb-2">
          <textarea
            ref={textareaRef}
            rows={1}
            value={text}
            onChange={handleInput}
            onKeyDown={handleKeyDown}
            placeholder="Ask anything about college admissions, hostel rules, fees, exams, scholarships..."
            disabled={isSending}
            className="w-full bg-transparent text-sm text-slate-100 placeholder-slate-500 resize-none focus:outline-none max-h-36 leading-relaxed"
          />
        </div>

        <div className="flex items-center justify-between px-3 py-2 border-t border-white/5 bg-surface-950/30 rounded-b-2xl">
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => setShowFilter(!showFilter)}
              className={`flex items-center gap-1 px-2 py-1 rounded-lg text-xs transition-colors ${
                selectedCategoryFilter || showFilter
                  ? 'text-brand-400 bg-brand-500/10 border border-brand-500/20'
                  : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
              }`}
              title="Filter by Category"
            >
              <Filter className="w-3.5 h-3.5" />
              <span className="text-[11px] font-medium">
                {selectedCategoryFilter ? `Category: ${selectedCategoryFilter}` : 'Filter'}
              </span>
              {selectedCategoryFilter && (
                <X
                  className="w-3 h-3 ml-1 hover:text-rose-400"
                  onClick={(e) => {
                    e.stopPropagation();
                    setCategoryFilter('');
                  }}
                />
              )}
            </button>
          </div>

          <div className="flex items-center gap-2">
            <span className="text-[10px] text-slate-500 hidden sm:inline">
              Press <kbd className="px-1 py-0.5 rounded bg-surface-800 border border-white/10 font-mono text-[9px]">Enter ↵</kbd> to send
            </span>
            <button
              type="submit"
              disabled={!text.trim() || isSending}
              className={`flex items-center justify-center p-2 rounded-xl text-white transition-all shadow-md ${
                !text.trim() || isSending
                  ? 'bg-surface-800 text-slate-500 cursor-not-allowed border border-white/5'
                  : 'bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 shadow-brand-500/20 hover:scale-105 active:scale-95'
              }`}
            >
              <Send className="w-4 h-4" />
            </button>
          </div>
        </div>
      </form>
    </div>
  );
};
