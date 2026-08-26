import React from 'react';
import { Link } from 'react-router-dom';
import {
  GraduationCap,
  Bot,
  Layers,
  Database,
  CheckCircle2,
  ShieldCheck,
  Sparkles,
  ArrowRight,
  BookOpen,
  Search,
  FileCheck2,
  Zap
} from 'lucide-react';
import { useAuthStore } from '../store/authStore';

export const Landing = () => {
  const { isAuthenticated } = useAuthStore();

  return (
    <div className="flex flex-col min-h-screen">
      {/* Hero Section */}
      <section className="relative pt-20 pb-24 px-4 md:px-8 max-w-6xl mx-auto flex flex-col items-center text-center">
        <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-brand-500/10 border border-brand-500/20 text-brand-300 text-xs font-semibold mb-6 animate-fade-in">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Next-Generation Retrieval-Augmented Generation (RAG)</span>
        </div>

        <h1 className="text-4xl sm:text-6xl font-extrabold text-white tracking-tight leading-[1.15] mb-6 max-w-4xl">
          Instant, Grounded Answers for <span className="bg-gradient-to-r from-brand-400 via-indigo-300 to-purple-400 bg-clip-text text-transparent">Every College Question</span>
        </h1>

        <p className="text-base sm:text-lg text-slate-300 max-w-2xl mb-10 leading-relaxed font-normal">
          CampusIQ pairs powerful semantic vector search with LLMs to deliver accurate, verifiable college information. No hallucinations, full citations.
        </p>

        <div className="flex flex-col sm:flex-row items-center gap-3 w-full sm:w-auto">
          <Link
            to={isAuthenticated ? '/dashboard' : '/login'}
            className="w-full sm:w-auto flex items-center justify-center gap-2 px-7 py-3.5 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-semibold text-sm shadow-xl shadow-brand-500/25 transition-all hover:scale-105 active:scale-95"
          >
            <span>{isAuthenticated ? 'Open Dashboard' : 'Get Started Now'}</span>
            <ArrowRight className="w-4 h-4" />
          </Link>

          <Link
            to="/register"
            className="w-full sm:w-auto flex items-center justify-center px-7 py-3.5 rounded-xl bg-surface-900/80 border border-white/10 hover:bg-surface-800 text-slate-200 font-semibold text-sm backdrop-blur-md transition-colors"
          >
            Create Free Account
          </Link>
        </div>

        {/* Demo Credentials Quick Callout */}
        <div className="mt-8 p-3 rounded-xl bg-surface-900/50 border border-white/10 text-xs text-slate-400 flex flex-wrap items-center justify-center gap-4">
          <span className="font-semibold text-slate-300">Quick Test Credentials:</span>
          <span>Student: <strong className="text-brand-300">student@college.edu</strong> / <strong className="text-brand-300">Student@12345</strong></span>
          <span>•</span>
          <span>Admin: <strong className="text-amber-300">admin@college.edu</strong> / <strong className="text-amber-300">Admin@12345</strong></span>
        </div>
      </section>

      {/* Interactive RAG Architecture Pipeline */}
      <section className="py-16 px-4 md:px-8 border-y border-white/5 bg-surface-900/20">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-2xl sm:text-3xl font-bold text-white mb-3">
              How the College RAG Pipeline Works
            </h2>
            <p className="text-xs sm:text-sm text-slate-400 max-w-xl mx-auto">
              Unlike generic chatbots that guess, CampusIQ strictly retrieves relevant paragraphs from uploaded college policies before formulating an answer.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-5 gap-3 relative">
            {/* Step 1 */}
            <div className="p-4 rounded-2xl bg-surface-900/80 border border-white/10 flex flex-col items-center text-center">
              <div className="w-10 h-10 rounded-xl bg-brand-500/10 text-brand-400 flex items-center justify-center mb-3">
                <BookOpen className="w-5 h-5" />
              </div>
              <h4 className="text-xs font-semibold text-white mb-1">1. Question Embedding</h4>
              <p className="text-[11px] text-slate-400">Student query is transformed into a dense vector embedding.</p>
            </div>

            {/* Step 2 */}
            <div className="p-4 rounded-2xl bg-surface-900/80 border border-white/10 flex flex-col items-center text-center">
              <div className="w-10 h-10 rounded-xl bg-indigo-500/10 text-indigo-400 flex items-center justify-center mb-3">
                <Database className="w-5 h-5" />
              </div>
              <h4 className="text-xs font-semibold text-white mb-1">2. ChromaDB Search</h4>
              <p className="text-[11px] text-slate-400">Retrieves top-5 most relevant college chunks with similarity scoring.</p>
            </div>

            {/* Step 3 */}
            <div className="p-4 rounded-2xl bg-surface-900/80 border border-white/10 flex flex-col items-center text-center">
              <div className="w-10 h-10 rounded-xl bg-purple-500/10 text-purple-400 flex items-center justify-center mb-3">
                <Layers className="w-5 h-5" />
              </div>
              <h4 className="text-xs font-semibold text-white mb-1">3. Context Assembly</h4>
              <p className="text-[11px] text-slate-400">Extracted source text & page numbers are structured with strict prompt bounds.</p>
            </div>

            {/* Step 4 */}
            <div className="p-4 rounded-2xl bg-surface-900/80 border border-white/10 flex flex-col items-center text-center">
              <div className="w-10 h-10 rounded-xl bg-cyan-500/10 text-cyan-400 flex items-center justify-center mb-3">
                <Bot className="w-5 h-5" />
              </div>
              <h4 className="text-xs font-semibold text-white mb-1">4. Grounded Synthesis</h4>
              <p className="text-[11px] text-slate-400">LLM constructs a concise answer strictly constrained to the context.</p>
            </div>

            {/* Step 5 */}
            <div className="p-4 rounded-2xl bg-surface-900/80 border border-white/10 flex flex-col items-center text-center">
              <div className="w-10 h-10 rounded-xl bg-emerald-500/10 text-emerald-400 flex items-center justify-center mb-3">
                <FileCheck2 className="w-5 h-5" />
              </div>
              <h4 className="text-xs font-semibold text-white mb-1">5. Verified Citation</h4>
              <p className="text-[11px] text-slate-400">Answer is returned with clickable document names, page numbers & match scores.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Feature Highlights Grid */}
      <section className="py-20 px-4 md:px-8 max-w-6xl mx-auto">
        <div className="text-center mb-14">
          <h2 className="text-2xl sm:text-3xl font-bold text-white mb-3">
            Engineered for Campus Accuracy & Administration
          </h2>
          <p className="text-xs sm:text-sm text-slate-400 max-w-xl mx-auto">
            Everything students and administrators need for transparent college information.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="p-6 rounded-2xl bg-surface-900/40 border border-white/10 hover:border-brand-500/30 transition-all space-y-3">
            <div className="w-10 h-10 rounded-xl bg-brand-500/10 text-brand-400 flex items-center justify-center">
              <ShieldCheck className="w-5 h-5" />
            </div>
            <h3 className="text-base font-semibold text-white">Anti-Hallucination Guardrails</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              If an answer is unavailable or low-relevance in the uploaded college knowledge base, the assistant explicitly states it rather than guessing.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-surface-900/40 border border-white/10 hover:border-brand-500/30 transition-all space-y-3">
            <div className="w-10 h-10 rounded-xl bg-indigo-500/10 text-indigo-400 flex items-center justify-center">
              <BookOpen className="w-5 h-5" />
            </div>
            <h3 className="text-base font-semibold text-white">Multi-Format Document Ingestion</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Upload PDF fee schedules, DOCX academic calendars, and TXT placement reports. Automated chunking, cleaning, and vector indexing.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-surface-900/40 border border-white/10 hover:border-brand-500/30 transition-all space-y-3">
            <div className="w-10 h-10 rounded-xl bg-emerald-500/10 text-emerald-400 flex items-center justify-center">
              <CheckCircle2 className="w-5 h-5" />
            </div>
            <h3 className="text-base font-semibold text-white">Feedback & Continuous Grounding</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Students can rate answers with thumbs up/down and feedback comments, allowing administrators to monitor knowledge gaps and update policies.
            </p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="mt-auto py-8 border-t border-white/5 text-center text-xs text-slate-500">
        <p>© 2026 CampusIQ — RAG-Based College Information Assistant. Designed to fulfill all specifications.</p>
      </footer>
    </div>
  );
};
