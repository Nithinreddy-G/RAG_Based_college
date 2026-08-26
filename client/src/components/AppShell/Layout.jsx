import React, { useState, useEffect } from 'react';
import { Outlet, useLocation } from 'react-router-dom';
import { Navbar } from './Navbar';
import { Sidebar } from './Sidebar';
import { useChatStore } from '../../store/chatStore';
import { useAuthStore } from '../../store/authStore';

export const Layout = () => {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const { isAuthenticated } = useAuthStore();
  const { fetchConversations } = useChatStore();
  const location = useLocation();

  useEffect(() => {
    if (isAuthenticated) {
      fetchConversations();
    }
  }, [isAuthenticated, fetchConversations]);

  const isChatPage = location.pathname.startsWith('/chat');

  return (
    <div className="min-h-screen flex flex-col bg-surface-950 text-slate-100">
      <Navbar
        onToggleSidebar={() => setSidebarOpen(!sidebarOpen)}
        sidebarOpen={sidebarOpen}
      />

      <div className="flex-1 flex overflow-hidden">
        {isAuthenticated && isChatPage && (
          <Sidebar
            isOpen={sidebarOpen}
            onClose={() => setSidebarOpen(false)}
          />
        )}

        <main className="flex-1 flex flex-col overflow-y-auto relative">
          <Outlet />
        </main>
      </div>
    </div>
  );
};
