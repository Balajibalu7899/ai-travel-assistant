"use strict";

// =========================================================
// Application configuration
// =========================================================

const API_BASE = "/api/v1";

const DEFAULT_CHAT_TITLE = "Travel Planning Assistant";

const STORAGE_PREFIX = "travelassist:active-conversation:";

const SIDEBAR_STORAGE_KEY = "travelassist:sidebar-collapsed";

const MAX_QUERY_LENGTH = 8000;

const TOAST_DURATION = 4000;

const mobileViewport = window.matchMedia("(max-width: 768px)");

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

// =========================================================
// Chat elements
// =========================================================

const chatApp = document.getElementById("chat-app");
const chatContainer = document.getElementById("chat-container");
const chatForm = document.getElementById("chat-form");
const chatTitle = document.getElementById("chat-title");

const queryInput = document.getElementById("query");

const sendButton = document.getElementById("send-button");

const sendButtonIcon = document.getElementById("send-button-icon");

const sendButtonSpinner = document.getElementById("send-button-spinner");

const newChatButton = document.getElementById("new-chat");

const statusLabel = document.getElementById("status");

const welcomeTemplate = document.getElementById("welcome").cloneNode(true);

const scrollBottomButton = document.getElementById("scroll-bottom-button");

// =========================================================
// Sidebar elements
// =========================================================

const sidebar = document.getElementById("sidebar");

const sidebarToggle = document.getElementById("sidebar-toggle");

const sidebarBackdrop = document.getElementById("sidebar-backdrop");

const closeSidebarButton = document.getElementById("close-sidebar-button");

const mainWorkspace = document.querySelector(".main");

// =========================================================
// Authentication elements
// =========================================================

const logoutButton = document.getElementById("logout-button");

const userName = document.getElementById("user-name");

const userEmail = document.getElementById("user-email");

const userAvatar = document.getElementById("user-avatar");

// =========================================================
// Conversation history elements
// =========================================================

const conversationList = document.getElementById("conversation-list");

const conversationSearch = document.getElementById("conversation-search");

const historyStatus = document.getElementById("conversation-history-status");

const historySkeleton = document.getElementById("history-skeleton");

const refreshConversationsButton = document.getElementById(
  "refresh-conversations-button",
);

// =========================================================
// Reusable templates
// =========================================================

const conversationItemTemplate = document.getElementById(
  "conversation-item-template",
);

const conversationGroupTemplate = document.getElementById(
  "conversation-group-template",
);

const messageActionsTemplate = document.getElementById(
  "message-actions-template",
);

const typingIndicatorTemplate = document.getElementById(
  "typing-indicator-template",
);

const toastTemplate = document.getElementById("toast-template");

const toastContainer = document.getElementById("toast-container");

// =========================================================
// Rename dialog elements
// =========================================================

const renameDialog = document.getElementById("rename-conversation-dialog");

const renameForm = document.getElementById("rename-conversation-form");

const renameInput = document.getElementById("rename-conversation-input");

const renameError = document.getElementById("rename-conversation-error");

const cancelRenameButton = document.getElementById("cancel-rename-button");

const confirmRenameButton = document.getElementById("confirm-rename-button");

// =========================================================
// Delete dialog elements
// =========================================================

const deleteDialog = document.getElementById("delete-conversation-dialog");

const deleteForm = document.getElementById("delete-conversation-form");

const deleteTitle = document.getElementById("delete-conversation-title");

const deleteError = document.getElementById("delete-conversation-error");

const cancelDeleteButton = document.getElementById("cancel-delete-button");

const confirmDeleteButton = document.getElementById("confirm-delete-button");

// =========================================================
// Application state
// =========================================================

let threadId = null;

let currentUserId = null;

let conversations = [];

let isAuthenticated = false;

let isRedirecting = false;

let isProcessing = false;

let isLoadingHistory = false;

let isInitializing = true;

let isLoggingOut = false;

let isSending = false;

let selectedRenameId = null;

let selectedDeleteId = null;

let historyRequest = null;

// =========================================================
// Browser storage
// =========================================================

function readStorage(key) {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
}

function writeStorage(key, value) {
  try {
    if (value === null) {
      localStorage.removeItem(key);
    } else {
      localStorage.setItem(key, value);
    }
  } catch {
    // The application remains usable without browser storage.
  }
}

function getStorageKey() {
  if (!currentUserId) {
    return null;
  }

  return `${STORAGE_PREFIX}${currentUserId}`;
}

function persistActiveConversation() {
  const key = getStorageKey();

  if (key) {
    writeStorage(key, threadId);
  }
}

function getStoredConversation() {
  const key = getStorageKey();

  return key ? readStorage(key) : null;
}

// =========================================================
// Authentication navigation
// =========================================================

function redirectToAuth() {
  if (isRedirecting) {
    return;
  }

  isRedirecting = true;
  isAuthenticated = false;

  closeMobileSidebar({ restoreFocus: false });

  chatApp.hidden = true;

  window.location.replace("/auth");
}

// =========================================================
// API error handling
// =========================================================

function getErrorMessage(data, fallback) {
  if (typeof data?.detail === "string") {
    return data.detail;
  }

  if (Array.isArray(data?.detail)) {
    const messages = data.detail
      .map((item) => item?.msg)
      .filter((message) => typeof message === "string");

    if (messages.length > 0) {
      return messages.join(". ");
    }
  }

  return fallback;
}

// =========================================================
// Authenticated API requests
// =========================================================

async function apiRequest(endpoint, method = "GET", body = undefined) {
  const session = await getSession();

  if (!session) {
    redirectToAuth();

    throw new Error("Authentication required.");
  }

  if (session.user.id !== currentUserId) {
    isAuthenticated = false;
    isRedirecting = true;

    chatApp.hidden = true;

    window.location.reload();

    throw new Error("Authentication account changed.");
  }

  const requestUserId = currentUserId;

  const options = {
    method,

    headers: {
      Authorization: `Bearer ${session.access_token}`,
      Accept: "application/json",
    },

    cache: "no-store",
  };

  if (body !== undefined) {
    options.headers["Content-Type"] = "application/json";

    options.body = JSON.stringify(body);
  }

  let response;

  try {
    response = await fetch(`${API_BASE}${endpoint}`, options);
  } catch {
    throw new Error(
      "Unable to connect to TravelAssist AI. Please check your connection.",
    );
  }

  // Ignore responses belonging to a previous account.

  if (requestUserId !== currentUserId || isRedirecting) {
    throw new Error("Authentication session changed.");
  }

  if (response.status === 401) {
    try {
      const client = await getAuthClient();

      await client.auth.signOut({
        scope: "local",
      });
    } catch {
      // Redirect even if the signout request fails.
    } finally {
      redirectToAuth();
    }

    throw new Error("Your session has expired. Please sign in again.");
  }

  let data = null;

  if (response.status !== 204) {
    const contentType = response.headers.get("content-type") || "";

    if (contentType.includes("application/json")) {
      try {
        data = await response.json();
      } catch {
        throw new Error("The server returned an invalid response.");
      }
    }
  }

  if (!response.ok) {
    const error = new Error(
      getErrorMessage(data, "Unable to process your request."),
    );

    error.status = response.status;

    throw error;
  }

  return data;
}

// =========================================================
// Toast notifications
// =========================================================

function showToast(message, type = "success") {
  if (isRedirecting) {
    return;
  }

  const fragment = toastTemplate.content.cloneNode(true);

  const toast = fragment.querySelector(".toast");

  const toastMessage = fragment.querySelector(".toast-message");

  const closeButton = fragment.querySelector(".toast-close-button");

  const icon = fragment.querySelector(".toast-icon use");

  toastMessage.textContent = message;

  if (type === "error") {
    toast.classList.add("error");

    icon?.setAttribute("href", "#icon-info");
  }

  let timeoutId;

  function dismissToast() {
    clearTimeout(timeoutId);

    if (toast.classList.contains("is-leaving")) {
      return;
    }

    if (reducedMotion.matches) {
      toast.remove();

      return;
    }

    toast.classList.add("is-leaving");

    window.setTimeout(() => {
      toast.remove();
    }, 220);
  }

  closeButton.addEventListener("click", dismissToast);

  // Prevent excessive notification stacking.

  while (toastContainer.children.length >= 3) {
    toastContainer.firstElementChild?.remove();
  }

  toastContainer.appendChild(fragment);

  timeoutId = window.setTimeout(dismissToast, TOAST_DURATION);
}

// =========================================================
// Sidebar navigation
// =========================================================

function updateSidebarAccessibility() {
  const isMobile = mobileViewport.matches;

  const isOpen = isMobile
    ? chatApp.classList.contains("sidebar-open")
    : !chatApp.classList.contains("sidebar-collapsed");

  sidebarToggle.setAttribute("aria-expanded", String(isOpen));

  sidebarToggle.setAttribute(
    "aria-label",
    isOpen ? "Close sidebar" : "Open sidebar",
  );

  sidebarToggle.title = isOpen ? "Close sidebar" : "Open sidebar";

  sidebar.setAttribute("aria-hidden", String(!isOpen));

  sidebar.inert = !isOpen;

  mainWorkspace.inert = isMobile && isOpen;

  sidebarBackdrop.hidden = !(isMobile && isOpen);

  if (isMobile && isOpen) {
    sidebar.setAttribute("role", "dialog");

    sidebar.setAttribute("aria-modal", "true");
  } else {
    sidebar.removeAttribute("role");

    sidebar.removeAttribute("aria-modal");
  }
}

function openMobileSidebar() {
  if (!mobileViewport.matches) {
    return;
  }

  chatApp.classList.add("sidebar-open");

  updateSidebarAccessibility();

  closeSidebarButton.focus();
}

function closeMobileSidebar({ restoreFocus = true } = {}) {
  const wasOpen = chatApp.classList.contains("sidebar-open");

  chatApp.classList.remove("sidebar-open");

  closeConversationMenus();

  if (wasOpen && restoreFocus && mobileViewport.matches && !chatApp.hidden) {
    mainWorkspace.inert = false;

    sidebarToggle.focus();
  }

  updateSidebarAccessibility();
}

function setDesktopSidebarCollapsed(collapsed, { persist = true } = {}) {
  if (collapsed && sidebar.contains(document.activeElement)) {
    sidebarToggle.focus();
  }

  chatApp.classList.toggle("sidebar-collapsed", collapsed);

  if (persist) {
    writeStorage(SIDEBAR_STORAGE_KEY, String(collapsed));
  }

  updateSidebarAccessibility();
}

function toggleSidebar() {
  if (mobileViewport.matches) {
    if (chatApp.classList.contains("sidebar-open")) {
      closeMobileSidebar();
    } else {
      openMobileSidebar();
    }

    return;
  }

  const collapsed = chatApp.classList.contains("sidebar-collapsed");

  setDesktopSidebarCollapsed(!collapsed);
}

function closeSidebar() {
  if (mobileViewport.matches) {
    closeMobileSidebar();
  } else {
    setDesktopSidebarCollapsed(true);
  }
}

function initializeSidebar() {
  const collapsed = readStorage(SIDEBAR_STORAGE_KEY) === "true";

  setDesktopSidebarCollapsed(collapsed, { persist: false });

  closeMobileSidebar({
    restoreFocus: false,
  });
}

function handleViewportChange() {
  closeMobileSidebar({
    restoreFocus: false,
  });

  updateSidebarAccessibility();

  updateScrollButton();
}

// =========================================================
// User profile
// =========================================================

function getUserInitials(name) {
  const words = String(name || "Traveler")
    .trim()
    .split(/\s+/)
    .filter(Boolean);

  if (words.length === 0) {
    return "T";
  }

  return words
    .slice(0, 2)
    .map((word) => Array.from(word)[0])
    .join("")
    .toUpperCase();
}

function renderUserProfile(user) {
  const name = user.user_metadata?.full_name || "Traveler";

  userName.textContent = name;

  userName.title = name;

  userEmail.textContent = user.email || "";

  userEmail.title = user.email || "";

  userAvatar.textContent = getUserInitials(name);
}

// =========================================================
// Interface state
// =========================================================

function isInteractionBlocked() {
  return (
    !isAuthenticated ||
    isProcessing ||
    isLoadingHistory ||
    isInitializing ||
    isRedirecting ||
    isLoggingOut
  );
}

function updateControls() {
  const blocked = isInteractionBlocked();

  sendButton.disabled = blocked;

  newChatButton.disabled = blocked;

  queryInput.disabled = blocked;

  conversationSearch.disabled = blocked;

  refreshConversationsButton.disabled = blocked;

  logoutButton.disabled =
    isProcessing ||
    isInitializing ||
    isLoadingHistory ||
    isLoggingOut ||
    isRedirecting;

  conversationList.querySelectorAll("button").forEach((button) => {
    button.disabled = blocked;
  });

  chatContainer.querySelectorAll(".suggestion").forEach((button) => {
    button.disabled = blocked;
  });

  chatApp.classList.toggle(
    "is-processing",
    isProcessing || isLoadingHistory || isLoggingOut,
  );

  refreshConversationsButton.classList.toggle("is-loading", isLoadingHistory);

  sendButtonIcon.hidden = isSending;

  sendButtonSpinner.hidden = !isSending;

  const sendLabel = isSending ? "Sending message" : "Send message";

  sendButton.setAttribute("aria-label", sendLabel);

  sendButton.title = sendLabel;

  chatForm.setAttribute("aria-busy", String(isSending));

  conversationList.setAttribute("aria-busy", String(isLoadingHistory));
}

function setProcessing(processing, status = "Processing...", sending = false) {
  isProcessing = processing;

  isSending = processing && sending;

  statusLabel.textContent = processing ? status : "Ready";

  updateControls();
}

// =========================================================
// Chat workspace helpers
// =========================================================

function updateScrollButton() {
  const hasMessages = chatContainer.querySelector(".message") !== null;

  const distanceFromBottom =
    chatContainer.scrollHeight -
    chatContainer.scrollTop -
    chatContainer.clientHeight;

  scrollBottomButton.hidden = !hasMessages || distanceFromBottom < 160;
}

function scrollToBottom(smooth = false) {
  chatContainer.scrollTo({
    top: chatContainer.scrollHeight,

    behavior: smooth && !reducedMotion.matches ? "smooth" : "auto",
  });

  updateScrollButton();
}

function focusComposer() {
  if (
    isInteractionBlocked() ||
    chatApp.hidden ||
    renameDialog.open ||
    deleteDialog.open ||
    chatApp.classList.contains("sidebar-open")
  ) {
    return;
  }

  // Avoid opening the mobile keyboard automatically.

  if (!mobileViewport.matches) {
    queryInput.focus({
      preventScroll: true,
    });
  }
}

function resetQueryInput() {
  queryInput.value = "";

  queryInput.style.height = "auto";
}

function setChatTitle(title = DEFAULT_CHAT_TITLE) {
  const safeTitle = title || DEFAULT_CHAT_TITLE;

  chatTitle.textContent = safeTitle;

  chatTitle.title = safeTitle;
}

function setHistoryStatus(message = "", isError = false) {
  historyStatus.textContent = message;

  historyStatus.hidden = !message;

  historyStatus.classList.toggle("error", isError);
}

function showDialogError(element, message = "") {
  element.textContent = message;

  element.hidden = !message;
}

// =========================================================
// Copy assistant responses
// =========================================================

async function copyResponse(text) {
  try {
    if (!navigator.clipboard?.writeText) {
      throw new Error("Clipboard unavailable.");
    }

    await navigator.clipboard.writeText(text);

    showToast("Response copied to clipboard.");
  } catch {
    showToast(
      "Unable to copy automatically. Please select and copy the response.",
      "error",
    );
  }
}

function addMessageActions(message, content) {
  const fragment = messageActionsTemplate.content.cloneNode(true);

  const copyButton = fragment.querySelector(".copy-message-button");

  copyButton.addEventListener("click", () => {
    copyResponse(content);
  });

  message.appendChild(fragment);
}

// =========================================================
// Chat message rendering
// =========================================================

function addMessage(
  role,
  content,
  isError = false,
  { actions = true, scroll = true, animate = true } = {},
) {
  const message = document.createElement("div");

  message.classList.add("message", role);

  if (isError) {
    message.classList.add("error");
  }

  if (!animate) {
    message.style.animation = "none";
  }

  const label = document.createElement("div");

  label.className = "message-label";

  label.textContent = role === "user" ? "You" : "TravelAssist AI";

  const messageContent = document.createElement("div");

  messageContent.className = "message-content";

  const text = String(content ?? "");

  if (role === "assistant" && !isError && window.marked && window.DOMPurify) {
    const html = window.marked.parse(text);

    messageContent.innerHTML = window.DOMPurify.sanitize(html, {
      USE_PROFILES: {
        html: true,
      },

      FORBID_TAGS: ["img", "iframe", "form", "style"],

      FORBID_ATTR: ["style"],
    });
  } else {
    messageContent.textContent = text;
  }

  message.append(label, messageContent);

  if (role === "assistant" && !isError && actions && text) {
    addMessageActions(message, text);
  }

  chatContainer.appendChild(message);

  if (scroll) {
    scrollToBottom();
  }

  return message;
}

// =========================================================
// Animated assistant loading indicator
// =========================================================

function showLoading() {
  const message = addMessage("assistant", "", false, {
    actions: false,
    scroll: false,
  });

  message.classList.add("loading");

  const messageContent = message.querySelector(".message-content");

  const indicator = typingIndicatorTemplate.content.cloneNode(true);

  messageContent.appendChild(indicator);

  scrollToBottom();

  return message;
}

// =========================================================
// Welcome screen
// =========================================================

function showWelcome() {
  chatContainer.replaceChildren(welcomeTemplate.cloneNode(true));

  updateScrollButton();

  updateControls();
}

// =========================================================
// Conversation menu management
// =========================================================

function closeConversationMenus() {
  conversationList.querySelectorAll(".conversation-menu").forEach((menu) => {
    menu.hidden = true;
  });

  conversationList
    .querySelectorAll(".conversation-menu-button")
    .forEach((button) => {
      button.setAttribute("aria-expanded", "false");
    });
}

// =========================================================
// Conversation date grouping
// =========================================================

function getConversationGroup(conversation) {
  const date = new Date(conversation.updated_at || conversation.created_at);

  if (Number.isNaN(date.getTime())) {
    return "Older";
  }

  const today = new Date();

  // Use calendar dates instead of elapsed 24-hour periods.

  const currentDay = Date.UTC(
    today.getFullYear(),
    today.getMonth(),
    today.getDate(),
  );

  const conversationDay = Date.UTC(
    date.getFullYear(),
    date.getMonth(),
    date.getDate(),
  );

  const days = Math.floor((currentDay - conversationDay) / 86400000);

  if (days <= 0) {
    return "Today";
  }

  if (days === 1) {
    return "Yesterday";
  }

  if (days <= 7) {
    return "Previous 7 days";
  }

  return "Older";
}

function getConversationTimestamp(conversation) {
  const timestamp = Date.parse(
    conversation.updated_at || conversation.created_at || "",
  );

  return Number.isNaN(timestamp) ? 0 : timestamp;
}

function getFilteredConversations() {
  const search = conversationSearch.value.trim().toLocaleLowerCase();

  return [...conversations]
    .filter((conversation) => {
      if (!search) {
        return true;
      }

      const title = String(
        conversation.title || "New conversation",
      ).toLocaleLowerCase();

      return title.includes(search);
    })
    .sort(
      (first, second) =>
        getConversationTimestamp(second) - getConversationTimestamp(first),
    );
}

// =========================================================
// Conversation item creation
// =========================================================

function createConversationItem(conversation) {
  const fragment = conversationItemTemplate.content.cloneNode(true);

  const container = fragment.querySelector(".conversation-item");

  const openButton = fragment.querySelector(".conversation-open-button");

  const titleElement = fragment.querySelector(".conversation-title");

  const menuButton = fragment.querySelector(".conversation-menu-button");

  const menu = fragment.querySelector(".conversation-menu");

  const renameButton = fragment.querySelector(".conversation-rename-button");

  const deleteButton = fragment.querySelector(".conversation-delete-button");

  const conversationId = conversation.thread_id;

  const title = conversation.title || "New conversation";

  container.dataset.threadId = conversationId;

  titleElement.textContent = title;

  openButton.title = title;

  openButton.setAttribute("aria-label", `Open conversation: ${title}`);

  menuButton.setAttribute("aria-label", `Actions for ${title}`);

  const active = conversationId === threadId;

  container.classList.toggle("active", active);

  if (active) {
    openButton.setAttribute("aria-current", "true");
  }

  openButton.addEventListener("click", () => {
    openConversation(conversationId);
  });

  menuButton.addEventListener("click", (event) => {
    event.stopPropagation();

    if (isInteractionBlocked()) {
      return;
    }

    const wasOpen = !menu.hidden;

    closeConversationMenus();

    if (!wasOpen) {
      menu.hidden = false;

      menuButton.setAttribute("aria-expanded", "true");
    }
  });

  renameButton.addEventListener("click", () => {
    openRenameDialog(conversation);
  });

  deleteButton.addEventListener("click", () => {
    openDeleteDialog(conversation);
  });

  return fragment;
}

// =========================================================
// Render grouped conversation history
// =========================================================

function renderConversations({ updateStatus = true } = {}) {
  conversationList.replaceChildren();

  const filtered = getFilteredConversations();

  if (filtered.length === 0) {
    if (updateStatus) {
      if (conversationSearch.value.trim()) {
        setHistoryStatus("No matching conversations.");
      } else {
        setHistoryStatus("No conversations yet.");
      }
    }

    updateControls();

    return;
  }

  const groups = new Map([
    ["Today", []],
    ["Yesterday", []],
    ["Previous 7 days", []],
    ["Older", []],
  ]);

  for (const conversation of filtered) {
    const groupName = getConversationGroup(conversation);

    groups.get(groupName).push(conversation);
  }

  const fragment = document.createDocumentFragment();

  for (const [groupName, items] of groups) {
    if (items.length === 0) {
      continue;
    }

    const group = conversationGroupTemplate.content.cloneNode(true);

    const title = group.querySelector(".conversation-group-title");

    const container = group.querySelector(".conversation-group-items");

    title.textContent = groupName;

    for (const conversation of items) {
      container.appendChild(createConversationItem(conversation));
    }

    fragment.appendChild(group);
  }

  conversationList.appendChild(fragment);

  if (updateStatus) {
    setHistoryStatus();
  }

  updateControls();
}

// =========================================================
// Conversation history loading
// =========================================================

async function fetchConversations({ silent = false } = {}) {
  isLoadingHistory = true;

  historySkeleton.hidden = conversations.length > 0;

  if (!silent) {
    setHistoryStatus("Loading conversations...");
  }

  updateControls();

  try {
    const data = await apiRequest("/conversations", "GET");

    if (!Array.isArray(data?.conversations)) {
      throw new Error("Invalid conversation history response.");
    }

    conversations = data.conversations;

    renderConversations();

    const activeConversation = conversations.find(
      (conversation) => conversation.thread_id === threadId,
    );

    if (activeConversation) {
      setChatTitle(activeConversation.title);
    }

    return true;
  } catch (error) {
    if (!isRedirecting) {
      setHistoryStatus(error.message || "Unable to load conversations.", true);

      if (!silent) {
        showToast("Unable to refresh conversation history.", "error");
      }
    }

    return false;
  } finally {
    historySkeleton.hidden = true;

    isLoadingHistory = false;

    updateControls();
  }
}

async function loadConversations(options = {}) {
  if (!isAuthenticated || isRedirecting) {
    return false;
  }

  if (historyRequest) {
    return historyRequest;
  }

  historyRequest = fetchConversations(options);

  try {
    return await historyRequest;
  } finally {
    historyRequest = null;
  }
}

// =========================================================
// Create a persistent conversation
// =========================================================

async function createConversation() {
  const data = await apiRequest("/conversations", "POST");

  if (!data?.thread_id) {
    throw new Error("Unable to create conversation.");
  }

  threadId = data.thread_id;

  const timestamp = new Date().toISOString();

  conversations = [
    {
      thread_id: threadId,

      title: "New conversation",

      created_at: timestamp,

      updated_at: timestamp,
    },

    ...conversations.filter(
      (conversation) => conversation.thread_id !== threadId,
    ),
  ];

  conversationSearch.value = "";

  persistActiveConversation();

  setChatTitle("New conversation");

  renderConversations();
}

// =========================================================
// Open a saved conversation
// =========================================================

async function openConversation(conversationId, { restoring = false } = {}) {
  if (
    !conversationId ||
    !isAuthenticated ||
    isProcessing ||
    isRedirecting ||
    isLoggingOut ||
    isLoadingHistory ||
    (isInitializing && !restoring)
  ) {
    return false;
  }

  closeConversationMenus();

  setProcessing(true, "Loading conversation...");

  try {
    const data = await apiRequest(
      `/conversations/${encodeURIComponent(conversationId)}`,
      "GET",
    );

    if (data?.thread_id !== conversationId || !Array.isArray(data.messages)) {
      throw new Error("Invalid conversation response.");
    }

    threadId = data.thread_id;

    persistActiveConversation();

    setChatTitle(data.title || "New conversation");

    chatContainer.replaceChildren();

    if (data.messages.length === 0) {
      showWelcome();
    } else {
      const validMessages = data.messages.filter(
        (message) => message.role === "user" || message.role === "assistant",
      );

      if (validMessages.length === 0) {
        showWelcome();
      } else {
        for (const message of validMessages) {
          addMessage(message.role, message.content, false, {
            scroll: false,
            animate: false,
          });
        }
      }
    }

    resetQueryInput();

    renderConversations();

    closeMobileSidebar({
      restoreFocus: false,
    });

    scrollToBottom();

    return true;
  } catch (error) {
    if (error.status === 404) {
      conversations = conversations.filter(
        (conversation) => conversation.thread_id !== conversationId,
      );

      if (
        threadId === conversationId ||
        getStoredConversation() === conversationId
      ) {
        threadId = null;

        persistActiveConversation();

        setChatTitle();

        showWelcome();

        resetQueryInput();
      }

      renderConversations();
    }

    if (!isRedirecting) {
      showToast(error.message || "Unable to open conversation.", "error");
    }

    return false;
  } finally {
    setProcessing(false);

    focusComposer();
  }
}

// =========================================================
// Start a new conversation
// =========================================================

function startNewChat() {
  if (isInteractionBlocked()) {
    return;
  }

  closeConversationMenus();

  threadId = null;

  persistActiveConversation();

  conversationSearch.value = "";

  showWelcome();

  setChatTitle();

  resetQueryInput();

  statusLabel.textContent = "Ready";

  renderConversations();

  closeMobileSidebar({
    restoreFocus: false,
  });

  scrollToBottom();

  focusComposer();
}

// =========================================================
// Send a message to the travel agent
// =========================================================

async function sendMessage(rawQuery) {
  const query = String(rawQuery ?? "").trim();

  if (!query || isInteractionBlocked()) {
    return;
  }

  if (query.length > MAX_QUERY_LENGTH) {
    showToast("Your message cannot exceed 8000 characters.", "error");

    return;
  }

  closeConversationMenus();

  setProcessing(true, "Planning your trip...", true);

  let loadingMessage = null;

  try {
    if (!threadId) {
      await createConversation();
    }

    document.getElementById("welcome")?.remove();

    addMessage("user", query);

    resetQueryInput();

    loadingMessage = showLoading();

    const data = await apiRequest("/chat", "POST", {
      thread_id: threadId,
      query,
    });

    loadingMessage.remove();

    loadingMessage = null;

    if (typeof data?.answer !== "string") {
      throw new Error("Invalid assistant response.");
    }

    addMessage("assistant", data.answer);

    persistActiveConversation();

    await loadConversations({
      silent: true,
    });
  } catch (error) {
    loadingMessage?.remove();

    if (!isRedirecting) {
      document.getElementById("welcome")?.remove();

      addMessage(
        "assistant",

        error.message || "Something went wrong. Please try again.",

        true,
      );
    }

    if (error.status === 404) {
      const missingThreadId = threadId;

      threadId = null;

      persistActiveConversation();

      setChatTitle();

      conversations = conversations.filter(
        (conversation) => conversation.thread_id !== missingThreadId,
      );

      renderConversations();

      await loadConversations({
        silent: true,
      });
    }
  } finally {
    setProcessing(false);

    updateScrollButton();

    focusComposer();
  }
}

// =========================================================
// Restore the active conversation
// =========================================================

async function restoreActiveConversation() {
  const storedThreadId = getStoredConversation();

  if (!storedThreadId) {
    return;
  }

  await openConversation(storedThreadId, {
    restoring: true,
  });
}

// =========================================================
// Rename conversation dialog
// =========================================================

function openRenameDialog(conversation) {
  if (isInteractionBlocked()) {
    return;
  }

  closeConversationMenus();

  selectedRenameId = conversation.thread_id;

  renameInput.value = conversation.title || "New conversation";

  showDialogError(renameError);

  renameInput.disabled = false;

  confirmRenameButton.disabled = false;

  cancelRenameButton.disabled = false;

  renameDialog.showModal();

  renameInput.focus();

  renameInput.select();
}

function closeRenameDialog() {
  if (isProcessing) {
    return;
  }

  renameDialog.close();

  selectedRenameId = null;

  showDialogError(renameError);
}

async function renameConversation(event) {
  event.preventDefault();

  if (!selectedRenameId || isInteractionBlocked()) {
    return;
  }

  const title = renameInput.value.trim();

  if (!title) {
    showDialogError(renameError, "Conversation title cannot be empty.");

    return;
  }

  if (title.length > 200) {
    showDialogError(
      renameError,
      "Conversation title cannot exceed 200 characters.",
    );

    return;
  }

  const conversationId = selectedRenameId;

  showDialogError(renameError);

  setProcessing(true, "Renaming conversation...");

  renameInput.disabled = true;

  confirmRenameButton.disabled = true;

  cancelRenameButton.disabled = true;

  confirmRenameButton.textContent = "Saving...";

  try {
    const data = await apiRequest(
      `/conversations/${encodeURIComponent(conversationId)}`,

      "PATCH",

      { title },
    );

    if (typeof data?.title !== "string") {
      throw new Error("Invalid rename response.");
    }

    conversations = conversations.map((conversation) => {
      if (conversation.thread_id !== conversationId) {
        return conversation;
      }

      return {
        ...conversation,

        title: data.title,

        updated_at: new Date().toISOString(),
      };
    });

    if (threadId === conversationId) {
      setChatTitle(data.title);
    }

    renameDialog.close();

    selectedRenameId = null;

    renderConversations();

    showToast("Conversation renamed successfully.");

    await loadConversations({
      silent: true,
    });
  } catch (error) {
    if (!isRedirecting) {
      showDialogError(
        renameError,

        error.message || "Unable to rename conversation.",
      );
    }
  } finally {
    renameInput.disabled = false;

    confirmRenameButton.disabled = false;

    cancelRenameButton.disabled = false;

    confirmRenameButton.textContent = "Save changes";

    setProcessing(false);

    focusComposer();
  }
}

// =========================================================
// Delete conversation dialog
// =========================================================

function openDeleteDialog(conversation) {
  if (isInteractionBlocked()) {
    return;
  }

  closeConversationMenus();

  selectedDeleteId = conversation.thread_id;

  deleteTitle.textContent = conversation.title || "New conversation";

  showDialogError(deleteError);

  confirmDeleteButton.disabled = false;

  cancelDeleteButton.disabled = false;

  deleteDialog.showModal();

  cancelDeleteButton.focus();
}

function closeDeleteDialog() {
  if (isProcessing) {
    return;
  }

  deleteDialog.close();

  selectedDeleteId = null;

  showDialogError(deleteError);
}

async function deleteConversation(event) {
  event.preventDefault();

  if (!selectedDeleteId || isInteractionBlocked()) {
    return;
  }

  const conversationId = selectedDeleteId;

  showDialogError(deleteError);

  setProcessing(true, "Deleting conversation...");

  confirmDeleteButton.disabled = true;

  cancelDeleteButton.disabled = true;

  confirmDeleteButton.textContent = "Deleting...";

  try {
    await apiRequest(
      `/conversations/${encodeURIComponent(conversationId)}`,

      "DELETE",
    );

    conversations = conversations.filter(
      (conversation) => conversation.thread_id !== conversationId,
    );

    if (threadId === conversationId) {
      threadId = null;

      persistActiveConversation();

      setChatTitle();

      showWelcome();

      resetQueryInput();
    }

    deleteDialog.close();

    selectedDeleteId = null;

    renderConversations();

    showToast("Conversation deleted successfully.");

    await loadConversations({
      silent: true,
    });
  } catch (error) {
    if (!isRedirecting) {
      showDialogError(
        deleteError,

        error.message || "Unable to delete conversation.",
      );
    }
  } finally {
    confirmDeleteButton.disabled = false;

    cancelDeleteButton.disabled = false;

    confirmDeleteButton.textContent = "Delete";

    setProcessing(false);

    focusComposer();
  }
}

// =========================================================
// Initialize authenticated application
// =========================================================

async function initializeChat() {
  initializeSidebar();

  updateControls();

  try {
    const client = await getAuthClient();

    const { data, error } = await client.auth.getSession();

    if (error) {
      throw error;
    }

    const session = data.session;

    if (!session) {
      redirectToAuth();

      return;
    }

    const user = session.user;

    currentUserId = user.id;

    isAuthenticated = true;

    renderUserProfile(user);

    // Keep this callback synchronous.
    // Do not execute asynchronous Supabase calls here.

    client.auth.onAuthStateChange((event, nextSession) => {
      if (event === "SIGNED_OUT") {
        threadId = null;

        conversations = [];

        currentUserId = null;

        redirectToAuth();

        return;
      }

      if (
        nextSession?.user?.id &&
        currentUserId &&
        nextSession.user.id !== currentUserId
      ) {
        isAuthenticated = false;

        isRedirecting = true;

        chatApp.hidden = true;

        window.location.reload();
      }
    });

    chatApp.hidden = false;

    updateSidebarAccessibility();

    await loadConversations({
      silent: true,
    });

    if (!isRedirecting) {
      await restoreActiveConversation();
    }
  } catch (error) {
    if (!isRedirecting) {
      isAuthenticated = false;

      chatApp.hidden = false;

      statusLabel.textContent = "Authentication error";

      setHistoryStatus("Unable to initialize authentication.", true);

      document.getElementById("welcome")?.remove();

      addMessage(
        "assistant",

        "Unable to initialize session: " + (error.message || "Unknown error."),

        true,
      );
    }
  } finally {
    isInitializing = false;

    updateControls();

    updateScrollButton();

    focusComposer();
  }
}

// =========================================================
// Logout
// =========================================================

async function logout() {
  if (
    isProcessing ||
    isLoadingHistory ||
    isInitializing ||
    isLoggingOut ||
    isRedirecting
  ) {
    return;
  }

  isLoggingOut = true;

  statusLabel.textContent = "Signing out...";

  updateControls();

  try {
    const client = await getAuthClient();

    const { error } = await client.auth.signOut();

    if (error) {
      throw error;
    }

    threadId = null;

    conversations = [];

    currentUserId = null;

    redirectToAuth();
  } catch {
    if (!isRedirecting) {
      showToast("Unable to sign out. Please try again.", "error");
    }
  } finally {
    isLoggingOut = false;

    if (!isRedirecting) {
      statusLabel.textContent = "Ready";

      updateControls();
    }
  }
}

// =========================================================
// Chat event listeners
// =========================================================

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();

  sendMessage(queryInput.value);
});

newChatButton.addEventListener("click", startNewChat);

queryInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
    event.preventDefault();

    sendMessage(queryInput.value);
  }
});

queryInput.addEventListener("input", () => {
  queryInput.style.height = "auto";

  queryInput.style.height = `${Math.min(queryInput.scrollHeight, 180)}px`;
});

chatContainer.addEventListener("click", (event) => {
  const suggestion = event.target.closest(".suggestion");

  if (!suggestion) {
    return;
  }

  sendMessage(suggestion.dataset.query || suggestion.textContent);
});

chatContainer.addEventListener("scroll", updateScrollButton, {
  passive: true,
});

scrollBottomButton.addEventListener("click", () => {
  scrollToBottom(true);
});

// =========================================================
// Sidebar event listeners
// =========================================================

sidebarToggle.addEventListener("click", toggleSidebar);

closeSidebarButton.addEventListener("click", closeSidebar);

sidebarBackdrop.addEventListener("click", () => {
  closeMobileSidebar();
});

mobileViewport.addEventListener("change", handleViewportChange);

window.addEventListener("resize", updateScrollButton);

// =========================================================
// Conversation history event listeners
// =========================================================

conversationSearch.addEventListener("input", () => {
  if (isInteractionBlocked()) {
    return;
  }

  closeConversationMenus();

  renderConversations();
});

refreshConversationsButton.addEventListener("click", async () => {
  if (isInteractionBlocked()) {
    return;
  }

  closeConversationMenus();

  const success = await loadConversations();

  if (success) {
    showToast("Conversation history refreshed.");
  }
});

// =========================================================
// Global interface event listeners
// =========================================================

document.addEventListener("click", (event) => {
  if (!event.target.closest(".conversation-actions")) {
    closeConversationMenus();
  }
});

document.addEventListener("keydown", (event) => {
  if (renameDialog.open || deleteDialog.open) {
    return;
  }

  if (event.key === "Escape") {
    closeConversationMenus();

    if (mobileViewport.matches && chatApp.classList.contains("sidebar-open")) {
      closeMobileSidebar();
    }
  }

  // Keep keyboard focus inside the mobile drawer.

  if (
    event.key === "Tab" &&
    mobileViewport.matches &&
    chatApp.classList.contains("sidebar-open")
  ) {
    const focusable = [
      ...sidebar.querySelectorAll(
        'button:not(:disabled), input:not(:disabled), [href], [tabindex="0"]',
      ),
    ].filter((element) => element.getClientRects().length > 0);

    const first = focusable[0];

    const last = focusable[focusable.length - 1];

    if (!first || !last) {
      return;
    }

    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();

      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();

      first.focus();
    }
  }
});

// =========================================================
// Rename dialog event listeners
// =========================================================

renameForm.addEventListener("submit", renameConversation);

cancelRenameButton.addEventListener("click", closeRenameDialog);

renameDialog.addEventListener("cancel", (event) => {
  event.preventDefault();

  closeRenameDialog();
});

// =========================================================
// Delete dialog event listeners
// =========================================================

deleteForm.addEventListener("submit", deleteConversation);

cancelDeleteButton.addEventListener("click", closeDeleteDialog);

deleteDialog.addEventListener("cancel", (event) => {
  event.preventDefault();

  closeDeleteDialog();
});

// =========================================================
// Authentication event listeners
// =========================================================

logoutButton.addEventListener("click", logout);

// =========================================================
// Application entry point
// =========================================================

initializeChat();
