import React, { useState } from 'react';
import { FileText, ChevronDown, ChevronUp, Sparkles, Tag, Building2 } from 'lucide-react';

export const SourceCard = ({ source, index }) => {
  const [expanded, setExpanded] = useState(false);

  const scorePercentage = Math.round((source.score || 0) * 100);

  return (
    <div className="rounded-xl border border-white/10 bg-surface-900/80 backdrop-blur-md overflow-hidden transition-all duration-200 hover:border-brand-500/40 hover:shadow-lg hover:shadow-brand-500/5">
      <div
        onClick={() => setExpanded(!expanded)}
        className="flex items-center justify-between p-3 cursor-pointer select-none gap-3 hover:bg-white/[0.02]"
      >
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-8 h-8 rounded-lg bg-brand-500/10 border border-brand-500/20 flex items-center justify-center shrink-0 text-brand-400 font-semibold text-xs">
            <FileText className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <h4 className="text-xs font-semibold text-slate-200 truncate">
              {source.originalName || source.filename}
            </h4>
            <div className="flex items-center gap-2 text-[11px] text-slate-400 mt-0.5">
              <span className="bg-surface-800 text-slate-300 px-1.5 py-0.5 rounded text-[10px] font-medium">
                Page {source.pageNumber}
              </span>
              {source.category && (
                <span className="flex items-center gap-1 text-slate-400">
                  <Tag className="w-3 h-3 text-brand-400" />
                  {source.category}
                </span>
              )}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          {source.score > 0 && (
            <div className="flex items-center gap-1 px-2 py-0.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-[10px] font-semibold">
              <Sparkles className="w-2.5 h-2.5" />
              {scorePercentage}% match
            </div>
          )}
          <button className="text-slate-400 hover:text-slate-200 p-1">
            {expanded ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
          </button>
        </div>
      </div>

      {expanded && source.snippet && (
        <div className="px-3.5 pb-3.5 pt-1 text-xs text-slate-300 border-t border-white/5 bg-surface-950/40">
          <div className="font-mono text-[11px] leading-relaxed text-slate-300 bg-surface-900/60 p-2.5 rounded-lg border border-white/5">
            "{source.snippet}"
          </div>
          {source.department && (
            <div className="mt-2 flex items-center gap-1.5 text-[11px] text-slate-400">
              <Building2 className="w-3.5 h-3.5 text-brand-400" />
              <span>Department: <strong className="text-slate-300">{source.department}</strong></span>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
