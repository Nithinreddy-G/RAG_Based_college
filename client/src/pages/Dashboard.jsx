import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import {
  Sparkles,
  Search,
  MessageSquare,
  GraduationCap,
  Home,
  Calendar,
  Award,
  Briefcase,
  BookOpen,
  ArrowRight,
  Shield,
  Clock
} from 'lucide-react';
import { useAuthStore } from '../store/authStore';
import { useChatStore } from '../store/chatStore';

const KNOWLEDGE_CATEGORIES = [
  { name: 'Admissions', icon: GraduationCap, color: 'from-blue-500/20 to-indigo-500/20 text-blue-400', desc: 'Eligibility, application dates, fee cutoff' },
  { name: 'Hostel', icon: Home, color: 'from-emerald-500/20 to-teal-500/20 text-emerald-400', desc: 'Room rent, mess fees, timings, discipline' },
  { name: 'Examinations', icon: Calendar, color: 'from-amber-500/20 to-orange-500/20 text-amber-400', desc: 'Schedules, 75% attendance rule, CGPA scale' },
  { name: 'Scholarships', icon: Award, color: 'from-purple-500/20 to-pink-500/20 text-purple-400', desc: 'Merit waivers, need-based financial aid' },
  { name: 'Placements', icon: Briefcase, color: 'from-cyan-500/20 to-sky-500/20 text-cyan-400', desc: 'Internships, average CTC, recruiter list' },
  { name: 'Policies', icon: BookOpen, color: 'from-rose-500/20 to-red-500/20 text-rose-400', desc: 'Anti-ragging, code of conduct, campus rules' },
];

const SUGGESTED_QUESTIONS = [
  'What are the undergraduate admission requirements for 2026?',
  'What is the annual hostel fee and food service charges?',
  'When are the odd semester mid-term and end-term examinations?',
  'What scholarships and fee waivers are available for high CGPA?',
  'What is the placement cell policy and summer internship guidelines?'
];

export const Dashboard = () => {
  const { user } = useAuthStore();
  const { conversations, startNewConversation, sendMessage, setCategoryFilter } = useChatStore();
  const [query, setQuery] = useState('');
  const navigate = useNavigate();

  const handleAsk = (questionToAsk) => {
    const q = questionToAsk || query;
    if (!q || !q.trim()) return;
    startNewConversation();
    navigate('/chat');
    // Send message after routing
    setTimeout(() => {
      sendMessage(q.trim());
    }, 100);
  };

  const handleSelectCategory = (catName) => {
    setCategoryFilter(catName);
    navigate('/chat');
  };

  return (
    <div className="p-4 md:p-8 max-w-6xl mx-auto space-y-8 animate-fade-in">
      {/* Welcome Banner */}
      <div className="relative rounded-3xl p-6 sm:p-8 bg-gradient-to-r from-brand-900/50 via-indigo-950/40 to-surface-900 border border-brand-500/20 shadow-2xl overflow-hidden">
        <div className="relative z-10 space-y-3">
          <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-brand-500/20 border border-brand-500/30 text-brand-300 text-xs font-semibold">
            <Sparkles className="w-3.5 h-3.5" />
            <span>AI-Grounded College Information Assistant</span>
          </div>

          <h1 className="text-2xl sm:text-4xl font-extrabold text-white tracking-tight">
            Welcome back, {user?.name?.split(' ')[0] || 'Student'}! 👋
          </h1>
          <p className="text-xs sm:text-sm text-slate-300 max-w-xl leading-relaxed">
            Have a question about admissions, hostel rules, exam policies, or placements? Ask directly and get verified answers with page citations.
          </p>

          {/* Quick Ask Input */}
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleAsk();
            }}
            className="pt-2 flex flex-col sm:flex-row items-center gap-2 max-w-2xl"
          >
            <div className="relative w-full">
              <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Ask any college question..."
                className="w-full pl-10 pr-4 py-3 text-xs sm:text-sm rounded-2xl bg-surface-950/80 border border-white/15 text-slate-100 placeholder-slate-500 focus:border-brand-500 focus:outline-none shadow-inner"
              />
            </div>
            <button
              type="submit"
              disabled={!query.trim()}
              className="w-full sm:w-auto px-6 py-3 rounded-2xl bg-brand-600 hover:bg-brand-500 disabled:bg-surface-800 disabled:text-slate-500 text-white text-xs sm:text-sm font-semibold shadow-lg shadow-brand-500/20 transition-all shrink-0"
            >
              Ask Assistant
            </button>
          </form>
        </div>
      </div>

      {/* Suggested Questions Section */}
      <div className="space-y-3">
        <h3 className="text-sm font-bold uppercase tracking-wider text-slate-400 flex items-center gap-2">
          <MessageSquare className="w-4 h-4 text-brand-400" />
          <span>Suggested Inquiries</span>
        </h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {SUGGESTED_QUESTIONS.map((q, idx) => (
            <button
              key={idx}
              onClick={() => handleAsk(q)}
              className="p-3.5 rounded-2xl bg-surface-900/60 border border-white/5 hover:border-brand-500/30 hover:bg-surface-800/80 text-left transition-all group flex items-start justify-between gap-2"
            >
              <span className="text-xs text-slate-300 group-hover:text-white font-medium line-clamp-2">
                "{q}"
              </span>
              <ArrowRight className="w-4 h-4 text-slate-500 group-hover:text-brand-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
            </button>
          ))}
        </div>
      </div>

      {/* Knowledge Base Categories */}
      <div className="space-y-3">
        <h3 className="text-sm font-bold uppercase tracking-wider text-slate-400 flex items-center gap-2">
          <BookOpen className="w-4 h-4 text-brand-400" />
          <span>Knowledge Base Categories</span>
        </h3>
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
          {KNOWLEDGE_CATEGORIES.map((cat, idx) => {
            const Icon = cat.icon;
            return (
              <button
                key={idx}
                onClick={() => handleSelectCategory(cat.name)}
                className="p-4 rounded-2xl bg-surface-900/40 border border-white/5 hover:border-brand-500/30 hover:bg-surface-900/80 transition-all text-left group flex flex-col justify-between space-y-3"
              >
                <div className={`w-9 h-9 rounded-xl bg-gradient-to-br ${cat.color} flex items-center justify-center`}>
                  <Icon className="w-4 h-4" />
                </div>
                <div>
                  <h4 className="text-xs font-semibold text-slate-200 group-hover:text-brand-300">
                    {cat.name}
                  </h4>
                  <p className="text-[10px] text-slate-400 line-clamp-1 mt-0.5">
                    {cat.desc}
                  </p>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Recent Conversations */}
      {conversations.length > 0 && (
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-bold uppercase tracking-wider text-slate-400 flex items-center gap-2">
              <Clock className="w-4 h-4 text-brand-400" />
              <span>Recent Conversations</span>
            </h3>
            <Link to="/chat" className="text-xs text-brand-400 hover:text-brand-300 font-semibold">
              View All
            </Link>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
            {conversations.slice(0, 3).map((conv) => (
              <Link
                key={conv.id}
                to={`/chat/${conv.id}`}
                className="p-4 rounded-2xl bg-surface-900/40 border border-white/5 hover:border-brand-500/30 hover:bg-surface-800/60 transition-all space-y-2 block"
              >
                <div className="flex items-center gap-2 text-slate-300 text-xs font-semibold">
                  <MessageSquare className="w-4 h-4 text-brand-400 shrink-0" />
                  <span className="truncate">{conv.title}</span>
                </div>
                <div className="flex items-center justify-between text-[11px] text-slate-400">
                  <span>{conv.messageCount} messages</span>
                  <span>{new Date(conv.updatedAt).toLocaleDateString()}</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
