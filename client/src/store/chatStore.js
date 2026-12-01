import { create } from 'zustand';
import { chatApi, feedbackApi } from '../services/api';

export const useChatStore = create((set, get) => ({
  conversations: [],
  currentConversationId: null,
  messages: [],
  isLoading: false,
  isSending: false,
  error: null,
  selectedCategoryFilter: '',
  selectedDepartmentFilter: '',

  setCategoryFilter: (category) => set({ selectedCategoryFilter: category }),
  setDepartmentFilter: (dept) => set({ selectedDepartmentFilter: dept }),

  fetchConversations: async () => {
    try {
      const response = await chatApi.getConversations();
      set({ conversations: response.data });
    } catch (err) {
      console.error('Failed to fetch conversations:', err);
    }
  },

  loadConversation: async (id) => {
    set({ isLoading: true, currentConversationId: id, error: null });
    try {
      const response = await chatApi.getConversation(id);
      set({
        messages: response.data.messages || [],
        currentConversationId: id,
        isLoading: false,
      });
    } catch (err) {
      set({
        isLoading: false,
        error: 'Failed to load conversation history.',
      });
    }
  },

  startNewConversation: () => {
    set({
      currentConversationId: null,
      messages: [],
      error: null,
    });
  },

  sendMessage: async (question) => {
    if (!question || !question.trim()) return;

    const trimmedQuestion = question.trim();
    const tempUserMsg = {
      id: `temp-${Date.now()}`,
      question: trimmedQuestion,
      answer: null, // indicating waiting
      sources: [],
      createdAt: new Date().toISOString(),
    };

    set((state) => ({
      messages: [...state.messages, tempUserMsg],
      isSending: true,
      error: null,
    }));

    try {
      const payload = {
        question: trimmedQuestion,
        conversationId: get().currentConversationId,
        categoryFilter: get().selectedCategoryFilter || null,
        departmentFilter: get().selectedDepartmentFilter || null,
      };

      const response = await chatApi.sendMessage(payload);
      const chatData = response.data;

      // Replace temp message with server response
      set((state) => {
        const updatedMessages = state.messages.map((m) =>
          m.id === tempUserMsg.id
            ? {
                id: chatData.messageId,
                conversationId: chatData.conversationId,
                question: chatData.question,
                answer: chatData.answer,
                sources: chatData.sources || [],
                createdAt: chatData.createdAt,
                feedback: null,
              }
            : m
        );

        return {
          messages: updatedMessages,
          currentConversationId: chatData.conversationId,
          isSending: false,
        };
      });

      // Refresh conversations list in background
      get().fetchConversations();
    } catch (err) {
      const status = err.response?.status;
      const errorMsg = err.response?.data?.detail || (
        status === 404
          ? 'The chat API was not found (404). Please check the backend deployment and API URL.'
          : status === 429
            ? 'The AI service is receiving too many requests. Please wait a moment and try again.'
          : status === 502 || status === 503 || status === 504
            ? 'The AI service is temporarily unavailable. Please wait a moment and try again.'
            : status
              ? `The AI service returned HTTP ${status}. Please try again.`
              : 'Unable to reach the AI service. Check your connection and try again.'
      );
      // Mark failed message
      set((state) => ({
        messages: state.messages.filter((m) => m.id !== tempUserMsg.id),
        isSending: false,
        error: errorMsg,
      }));
    }
  },

  deleteConversation: async (id) => {
    try {
      await chatApi.deleteConversation(id);
      set((state) => {
        const nextConvs = state.conversations.filter((c) => c.id !== id);
        const isCurrent = state.currentConversationId === id;
        return {
          conversations: nextConvs,
          currentConversationId: isCurrent ? null : state.currentConversationId,
          messages: isCurrent ? [] : state.messages,
        };
      });
    } catch (err) {
      console.error('Failed to delete conversation:', err);
    }
  },

  submitFeedback: async (messageId, rating, comment = null) => {
    try {
      const response = await feedbackApi.submitFeedback({
        messageId,
        rating,
        comment,
      });

      set((state) => ({
        messages: state.messages.map((msg) =>
          msg.id === messageId
            ? {
                ...msg,
                feedback: {
                  id: response.data.id,
                  rating: response.data.rating,
                  comment: response.data.comment,
                },
              }
            : msg
        ),
      }));
      return true;
    } catch (err) {
      console.error('Failed to submit feedback:', err);
      return false;
    }
  },
}));
