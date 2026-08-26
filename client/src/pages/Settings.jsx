import React, { useState, useEffect } from 'react';
import { User, Lock, Mail, Shield, Check, AlertCircle, Activity, Server, Cpu } from 'lucide-react';
import { useAuthStore } from '../store/authStore';
import { healthApi } from '../services/api';
import { LoadingSpinner } from '../components/LoadingSpinner/LoadingSpinner';

export const Settings = () => {
  const { user, updateProfile, isLoading, error, logout } = useAuthStore();
  const [name, setName] = useState(user?.name || '');
  const [email, setEmail] = useState(user?.email || '');
  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [successMsg, setSuccessMsg] = useState('');
  const [healthStatus, setHealthStatus] = useState(null);

  useEffect(() => {
    healthApi.check()
      .then((res) => setHealthStatus(res.data))
      .catch(() => setHealthStatus({ status: 'offline' }));
  }, []);

  const handleUpdate = async (e) => {
    e.preventDefault();
    setSuccessMsg('');
    const payload = {};
    if (name !== user.name) payload.name = name;
    if (email !== user.email) payload.email = email;
    if (newPassword) {
      payload.currentPassword = currentPassword;
      payload.newPassword = newPassword;
    }

    if (Object.keys(payload).length === 0) return;

    const res = await updateProfile(payload);
    if (res.success) {
      setSuccessMsg('Profile updated successfully!');
      setCurrentPassword('');
      setNewPassword('');
    }
  };

  return (
    <div className="p-4 md:p-8 max-w-4xl mx-auto space-y-6 animate-fade-in">
      <div>
        <h1 className="text-2xl font-bold text-slate-100">Account & System Settings</h1>
        <p className="text-xs text-slate-400 mt-1">
          Manage your personal profile and view system runtime status
        </p>
      </div>

      {successMsg && (
        <div className="p-3.5 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs flex items-center gap-2">
          <Check className="w-4 h-4 text-emerald-400" />
          <span>{successMsg}</span>
        </div>
      )}

      {error && (
        <div className="p-3.5 rounded-xl bg-rose-500/10 border border-rose-500/20 text-rose-300 text-xs flex items-center gap-2">
          <AlertCircle className="w-4 h-4 text-rose-400" />
          <span>{error}</span>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Profile Card */}
        <div className="md:col-span-2 rounded-2xl bg-surface-900/60 border border-white/10 p-6 space-y-5">
          <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
            <User className="w-4 h-4 text-brand-400" />
            <span>Personal Information</span>
          </h3>

          <form onSubmit={handleUpdate} className="space-y-4">
            <div>
              <label className="block text-xs font-medium text-slate-300 mb-1.5">Full Name</label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="w-full px-3.5 py-2.5 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-100 focus:border-brand-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-medium text-slate-300 mb-1.5">Email Address</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="w-full px-3.5 py-2.5 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-100 focus:border-brand-500 focus:outline-none"
              />
            </div>

            <div className="pt-2 border-t border-white/5 space-y-3">
              <h4 className="text-xs font-semibold text-slate-300">Change Password (Optional)</h4>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="block text-[11px] text-slate-400 mb-1">Current Password</label>
                  <input
                    type="password"
                    value={currentPassword}
                    onChange={(e) => setCurrentPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full px-3 py-2 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-100 focus:border-brand-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-[11px] text-slate-400 mb-1">New Password</label>
                  <input
                    type="password"
                    value={newPassword}
                    onChange={(e) => setNewPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full px-3 py-2 text-xs rounded-xl bg-surface-950/80 border border-white/10 text-slate-100 focus:border-brand-500 focus:outline-none"
                  />
                </div>
              </div>
            </div>

            <div className="pt-3 flex justify-end">
              <button
                type="submit"
                disabled={isLoading}
                className="px-5 py-2 rounded-xl text-xs font-semibold bg-brand-600 hover:bg-brand-500 text-white shadow-md transition-all disabled:opacity-50"
              >
                {isLoading ? <LoadingSpinner size="sm" text="" /> : 'Save Changes'}
              </button>
            </div>
          </form>
        </div>

        {/* Status & Role Info */}
        <div className="space-y-4">
          <div className="rounded-2xl bg-surface-900/60 border border-white/10 p-5 space-y-3">
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400 flex items-center gap-2">
              <Shield className="w-3.5 h-3.5 text-brand-400" />
              <span>Role & Permissions</span>
            </h3>
            <div className="p-3 rounded-xl bg-surface-950/80 border border-white/5 space-y-1">
              <span className="text-[10px] text-slate-400 uppercase tracking-wider">Account Role</span>
              <p className="text-sm font-bold text-brand-300 capitalize">{user?.role || 'Student'}</p>
            </div>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              {user?.role === 'admin'
                ? 'You have administrative permissions to upload documents, trigger re-indexing, and manage knowledge base collections.'
                : 'You have full student access to search the knowledge base, ask questions, and review verified sources.'}
            </p>
          </div>

          <div className="rounded-2xl bg-surface-900/60 border border-white/10 p-5 space-y-3">
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400 flex items-center gap-2">
              <Activity className="w-3.5 h-3.5 text-emerald-400" />
              <span>System & RAG Health</span>
            </h3>
            <div className="space-y-2 text-xs">
              <div className="flex items-center justify-between p-2 rounded-lg bg-surface-950/60">
                <span className="text-slate-400 flex items-center gap-1.5">
                  <Server className="w-3.5 h-3.5 text-slate-400" /> Backend API
                </span>
                <span className="font-semibold text-emerald-400">
                  {healthStatus?.status === 'healthy' ? '● Online' : 'Checking...'}
                </span>
              </div>
              <div className="flex items-center justify-between p-2 rounded-lg bg-surface-950/60">
                <span className="text-slate-400 flex items-center gap-1.5">
                  <Cpu className="w-3.5 h-3.5 text-slate-400" /> LLM Mode
                </span>
                <span className="font-mono text-[11px] text-brand-300 uppercase">
                  {healthStatus?.llmProvider || 'fallback'}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
