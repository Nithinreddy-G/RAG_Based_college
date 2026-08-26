import React, { useState } from 'react';
import { Bot, User as UserIcon, ThumbsUp, ThumbsDown, Check, BookOpen, MessageSquareText } from 'lucide-react';
import { SourceCard } from '../SourceCard/SourceCard';
import { LoadingSpinner } from '../LoadingSpinner/LoadingSpinner';

export const MessageBubble = ({ message, onFeedback }) => {
  const [commentModalOpen, setCommentModalOpen] = useState(false);
  const [pendingRating, setPendingRating] = useState(null);
  const [feedbackComment, setFeedbackComment] = useState('');
  const [submittedFeedback, setSubmittedFeedback] = useState(message.feedback || null);

  const handleRatingClick = (rating) => {
    if (submittedFeedback?.rating === rating) return;
    setPendingRating(rating);
    setCommentModalOpen(true);
  };

  const submitFinalFeedback = async () => {
    if (!pendingRating) return;
    const ok = await onFeedback(message.id, pendingRating, feedbackComment);
    if (ok) {
      setSubmittedFeedback({ rating: pendingRating, comment: feedbackComment });
      setCommentModalOpen(false);
      setFeedbackComment('');
    }
  };

  const isGenerating = message.answer === null;

  return (
    <div className="flex flex-col gap-6 w-full max-w-4xl mx-auto py-2">
      {/* 1. Student Message */}
      <div className="flex items-start justify-end gap-3 animate-fade-in">
        <div className="flex flex-col items-end max-w-[80%]">
          <div className="flex items-center gap-1.5 mb-1 text-[11px] text-slate-400 font-medium mr-1">
            <span>You</span>
          </div>
          <div className="px-4 py-3 rounded-2xl rounded-tr-none bg-gradient-to-r from-brand-600 to-brand-500 text-white shadow-md shadow-brand-600/10 text-sm leading-relaxed whitespace-pre-wrap">
            {message.question}
          </div>
        </div>
        <div className="w-8 h-8 rounded-full bg-surface-800 border border-white/10 flex items-center justify-center text-slate-300 shrink-0 mt-4 shadow-sm">
          <UserIcon className="w-4 h-4" />
        </div>
      </div>

      {/* 2. AI Grounded Response */}
      <div className="flex items-start gap-3 animate-fade-in">
        <div className="w-8 h-8 rounded-full bg-gradient-to-tr from-brand-600 to-indigo-400 p-[1px] flex items-center justify-center shrink-0 mt-1 shadow-md shadow-brand-500/20">
          <div className="w-full h-full bg-surface-900 rounded-full flex items-center justify-center">
            <Bot className="w-4 h-4 text-brand-400" />
          </div>
        </div>

        <div className="flex flex-col gap-3 flex-1 min-w-0">
          <div className="flex items-center gap-2">
            <span className="text-xs font-semibold text-brand-300">College AI Assistant</span>
            <span className="text-[10px] px-1.5 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-mono font-medium">
              RAG Grounded
            </span>
          </div>

          <div className="p-4 rounded-2xl rounded-tl-none bg-surface-900/90 border border-white/10 text-slate-200 text-sm leading-relaxed shadow-lg backdrop-blur-md">
            {isGenerating ? (
              <div className="py-2">
                <LoadingSpinner size="sm" text="Retrieving college records & generating verified response..." />
              </div>
            ) : (
              <div className="space-y-2 whitespace-pre-wrap font-normal">
                {message.answer}
              </div>
            )}
          </div>

          {/* 3. Source References Section */}
          {!isGenerating && message.sources && message.sources.length > 0 && (
            <div className="flex flex-col gap-2 mt-1">
              <div className="flex items-center gap-1.5 text-xs font-semibold text-slate-300">
                <BookOpen className="w-3.5 h-3.5 text-brand-400" />
                <span>Verified Sources ({message.sources.length})</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {message.sources.map((src, idx) => (
                  <SourceCard key={idx} source={src} index={idx} />
                ))}
              </div>
            </div>
          )}

          {/* 4. Feedback Controls */}
          {!isGenerating && (
            <div className="flex items-center justify-between pt-1 text-xs text-slate-400">
              <div className="flex items-center gap-1">
                <span className="text-[11px] mr-1">Was this accurate?</span>
                <button
                  onClick={() => handleRatingClick('helpful')}
                  className={`flex items-center gap-1 px-2.5 py-1 rounded-lg border transition-all ${
                    submittedFeedback?.rating === 'helpful'
                      ? 'bg-emerald-500/20 border-emerald-500/40 text-emerald-300'
                      : 'border-white/5 bg-surface-800/40 hover:bg-surface-800 hover:text-slate-200'
                  }`}
                  title="Mark as Helpful"
                >
                  <ThumbsUp className="w-3 h-3" />
                  <span className="text-[11px]">Helpful</span>
                </button>

                <button
                  onClick={() => handleRatingClick('not_helpful')}
                  className={`flex items-center gap-1 px-2.5 py-1 rounded-lg border transition-all ${
                    submittedFeedback?.rating === 'not_helpful'
                      ? 'bg-rose-500/20 border-rose-500/40 text-rose-300'
                      : 'border-white/5 bg-surface-800/40 hover:bg-surface-800 hover:text-slate-200'
                  }`}
                  title="Mark as Not Helpful"
                >
                  <ThumbsDown className="w-3 h-3" />
                  <span className="text-[11px]">Not Helpful</span>
                </button>

                {submittedFeedback && (
                  <span className="text-[11px] text-emerald-400 flex items-center gap-1 ml-2 font-medium">
                    <Check className="w-3 h-3" /> Feedback received
                  </span>
                )}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Feedback Comment Modal */}
      {commentModalOpen && (
        <div className="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-md bg-surface-900 border border-white/10 rounded-2xl p-5 shadow-2xl animate-slide-up">
            <div className="flex items-center gap-2 mb-3">
              <MessageSquareText className="w-5 h-5 text-brand-400" />
              <h3 className="text-sm font-semibold text-slate-100">
                {pendingRating === 'helpful' ? '👍 What was helpful?' : '👎 What could be improved?'}
              </h3>
            </div>
            <p className="text-xs text-slate-400 mb-3">
              Help our college AI assistant improve by leaving optional feedback.
            </p>
            <textarea
              rows={3}
              value={feedbackComment}
              onChange={(e) => setFeedbackComment(e.target.value)}
              placeholder="Provide additional details (optional)..."
              className="w-full rounded-xl p-3 text-xs bg-surface-950/80 border border-white/10 text-slate-100 placeholder-slate-500 focus:border-brand-500 focus:outline-none resize-none mb-4"
            />
            <div className="flex items-center justify-end gap-2">
              <button
                onClick={() => {
                  setCommentModalOpen(false);
                  setPendingRating(null);
                }}
                className="px-3.5 py-1.5 rounded-lg text-xs font-medium text-slate-400 hover:text-slate-200 hover:bg-white/5 transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={submitFinalFeedback}
                className="px-4 py-1.5 rounded-lg text-xs font-medium bg-brand-600 hover:bg-brand-500 text-white shadow-md shadow-brand-600/20 transition-all"
              >
                Submit Feedback
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
