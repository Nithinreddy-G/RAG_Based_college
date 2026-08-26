import React, { useEffect, useRef } from 'react';
import { MessageBubble } from '../MessageBubble/MessageBubble';
import { Bot, Sparkles, BookOpen, GraduationCap, ShieldCheck, HelpCircle, AlertCircle } from 'lucide-react';

const SUGGESTED_PROMPTS = [
  {
    icon: GraduationCap,
    label: 'Hostel Fees & Rules',
    query: 'What is the hostel fee structure and what are the curfew timings?',
  },
  {
    icon: BookOpen,
    label: 'Admission Criteria',
    query: 'What are the undergraduate admission requirements and application dates for 2026?',
  },
  {
    icon: Sparkles,
    label: 'Scholarship Schemes',
    query: 'What merit and need-based scholarships are available?',
  },
  {
    icon: ShieldCheck,
    label: 'Exam Attendance Rules',
    query: 'What is the minimum mandatory attendance required to appear in semester exams?',
  },
];

export const ChatWindow = ({ messages, isSending, onFeedback, onSelectSuggested, error }) => {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isSending]);

  return (
    <div className="flex-1 overflow-y-auto px-4 py-6 md:px-8 space-y-6">
      {error && (
        <div className="max-w-4xl mx-auto p-3.5 rounded-xl bg-rose-500/10 border border-rose-500/20 text-rose-300 text-xs flex items-center gap-2.5 animate-slide-up">
          <AlertCircle className="w-4 h-4 shrink-0 text-rose-400" />
          <span>{error}</span>
        </div>
      )}

      {messages.length === 0 ? (
        <div className="h-full min-h-[420px] flex flex-col items-center justify-center text-center max-w-2xl mx-auto animate-fade-in py-8">
          <div className="w-16 h-16 rounded-3xl bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center shadow-xl shadow-brand-500/20 mb-5 animate-pulse-slow">
            <Bot className="w-8 h-8 text-white" />
          </div>

          <h2 className="text-2xl font-bold text-slate-100 tracking-tight mb-2">
            Campus Knowledge Assistant
          </h2>
          <p className="text-sm text-slate-400 max-w-md mb-8 leading-relaxed">
            Ask any question regarding college rules, fee schedules, admissions, scholarships, and exams. Every answer is grounded in official college records.
          </p>

          <div className="w-full grid grid-cols-1 sm:grid-cols-2 gap-3 text-left">
            {SUGGESTED_PROMPTS.map((item, idx) => {
              const Icon = item.icon;
              return (
                <button
                  key={idx}
                  onClick={() => onSelectSuggested(item.query)}
                  className="p-3.5 rounded-xl bg-surface-900/60 border border-white/5 hover:border-brand-500/40 hover:bg-surface-800/80 transition-all text-left group flex flex-col gap-1.5 shadow-sm"
                >
                  <div className="flex items-center gap-2 text-xs font-semibold text-slate-300 group-hover:text-brand-300">
                    <Icon className="w-4 h-4 text-brand-400" />
                    <span>{item.label}</span>
                  </div>
                  <p className="text-xs text-slate-400 group-hover:text-slate-300 line-clamp-2">
                    "{item.query}"
                  </p>
                </button>
              );
            })}
          </div>
        </div>
      ) : (
        <div className="space-y-6">
          {messages.map((msg, idx) => (
            <MessageBubble key={msg.id || idx} message={msg} onFeedback={onFeedback} />
          ))}
        </div>
      )}

      <div ref={bottomRef} />
    </div>
  );
};
