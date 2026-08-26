import React, { useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { ChatWindow } from '../components/ChatWindow/ChatWindow';
import { ChatInput } from '../components/ChatInput/ChatInput';
import { useChatStore } from '../store/chatStore';

export const Chat = () => {
  const { id } = useParams();
  const {
    messages,
    isSending,
    error,
    loadConversation,
    sendMessage,
    submitFeedback,
    currentConversationId,
    startNewConversation
  } = useChatStore();

  useEffect(() => {
    if (id && id !== currentConversationId) {
      loadConversation(id);
    }
  }, [id, currentConversationId, loadConversation]);

  const handleSend = (question) => {
    sendMessage(question);
  };

  const handleSelectSuggested = (prompt) => {
    sendMessage(prompt);
  };

  const handleFeedback = (messageId, rating, comment) => {
    return submitFeedback(messageId, rating, comment);
  };

  return (
    <div className="flex-1 flex flex-col h-[calc(100vh-4rem)] overflow-hidden">
      <ChatWindow
        messages={messages}
        isSending={isSending}
        error={error}
        onFeedback={handleFeedback}
        onSelectSuggested={handleSelectSuggested}
      />

      <div className="p-4 border-t border-white/5 bg-surface-950/80 backdrop-blur-xl">
        <ChatInput onSend={handleSend} isSending={isSending} />
      </div>
    </div>
  );
};
