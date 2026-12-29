"use strict";

// Authentication elements

const authCard = document.querySelector(".auth-card");

const authForm = document.getElementById("auth-form");
const authTitle = document.getElementById("auth-title");
const authSubtitle = document.getElementById("auth-subtitle");

const authSubmit = document.getElementById("auth-submit");
const authSubmitLabel = document.getElementById("auth-submit-label");
const authSubmitIcon = document.getElementById("auth-submit-icon");
const authSpinner = document.getElementById("auth-spinner");

const toggleAuth = document.getElementById("toggle-auth");

const nameGroup = document.getElementById("name-group");
const fullName = document.getElementById("full-name");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const passwordToggle = document.getElementById("password-toggle");

const authMessage = document.getElementById("auth-message");

// Application state

let isSignup = false;
let isProcessing = false;
let isRedirecting = false;
let isInitialized = false;

// Password visibility icons

const EYE_ICON = `
  <svg
    width="20"
    height="20"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.7"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <path d="
      M2 12s3.5-7 10-7
      10 7 10 7
      -3.5 7-10 7
      -10-7-10-7
    "></path>

    <circle cx="12" cy="12" r="3"></circle>
  </svg>
`;

const EYE_OFF_ICON = `
  <svg
    width="20"
    height="20"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.7"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <path d="
      M3 3l18 18
    "></path>

    <path d="
      M10.58 10.58
      a2 2 0 0 0 2.84 2.84
    "></path>

    <path d="
      M9.88 5.09
      A10.94 10.94 0 0 1 12 5
      c6.5 0 10 7 10 7
      a13.5 13.5 0 0 1-2.04 2.84
    "></path>

    <path d="
      M6.53 6.53
      C3.6 8.45 2 12 2 12
      s3.5 7 10 7
      a10.8 10.8 0 0 0 5.47-1.47
    "></path>
  </svg>
`;

// Authentication feedback

function clearMessage() {
  authMessage.textContent = "";
  authMessage.className = "";
}

function showMessage(message, type = "error") {
  clearMessage();

  authMessage.className = type;

  authMessage.textContent = message;
}

// Form state management

function updateControls() {
  const blocked = isProcessing || isRedirecting || !isInitialized;

  authSubmit.disabled = blocked;
  toggleAuth.disabled = blocked;

  fullName.disabled = blocked;
  emailInput.disabled = blocked;
  passwordInput.disabled = blocked;
  passwordToggle.disabled = blocked;
}

function setProcessing(processing) {
  isProcessing = processing;

  authForm.setAttribute("aria-busy", String(processing));

  authSubmitIcon.hidden = processing;
  authSpinner.hidden = !processing;

  if (processing) {
    authSubmitLabel.textContent = isSignup
      ? "Creating account..."
      : "Signing in...";
  } else {
    authSubmitLabel.textContent = isSignup ? "Sign up" : "Sign in";
  }

  updateControls();
}

// Password visibility

function setPasswordVisibility(visible) {
  passwordInput.type = visible ? "text" : "password";

  passwordToggle.innerHTML = visible ? EYE_OFF_ICON : EYE_ICON;

  const label = visible ? "Hide password" : "Show password";

  passwordToggle.setAttribute("aria-label", label);

  passwordToggle.setAttribute("title", label);

  passwordToggle.setAttribute("aria-pressed", String(visible));
}

function togglePasswordVisibility() {
  if (isProcessing || isRedirecting || !isInitialized) {
    return;
  }

  const visible = passwordInput.type === "password";

  setPasswordVisibility(visible);
}

// Authentication mode animation

function animateAuthMode() {
  authCard.classList.remove("mode-transition");

  // Restart the CSS entrance animation.

  void authCard.offsetWidth;

  authCard.classList.add("mode-transition");
}

// Signin and signup mode management

function updateAuthMode({ animate = true } = {}) {
  authTitle.textContent = isSignup ? "Create account" : "Welcome back";

  authSubtitle.textContent = isSignup
    ? "Start planning your next adventure."
    : "Sign in to continue your adventure.";

  authSubmitLabel.textContent = isSignup ? "Sign up" : "Sign in";

  toggleAuth.textContent = isSignup
    ? "Already registered? Sign in"
    : "New user? Create account";

  nameGroup.hidden = !isSignup;

  fullName.required = isSignup;

  passwordInput.autocomplete = isSignup ? "new-password" : "current-password";

  if (isSignup) {
    passwordInput.minLength = 8;
  } else {
    passwordInput.removeAttribute("minlength");
  }

  document.title = isSignup
    ? "Create account | TravelAssist AI"
    : "Sign in | TravelAssist AI";

  setPasswordVisibility(false);

  clearMessage();

  if (animate) {
    animateAuthMode();
  }
}

// Switch between signin and signup

function switchAuthMode() {
  if (isProcessing || isRedirecting || !isInitialized) {
    return;
  }

  isSignup = !isSignup;

  passwordInput.value = "";

  updateAuthMode();

  if (isSignup) {
    fullName.focus();
  } else {
    emailInput.focus();
  }
}

// Redirect after successful authentication

function redirectToChat() {
  if (isRedirecting) {
    return;
  }

  isRedirecting = true;

  updateControls();

  window.location.replace("/");
}

// Account registration

async function signup(client, email, password) {
  const { data, error } = await client.auth.signUp({
    email,
    password,

    options: {
      data: {
        full_name: fullName.value.trim(),
      },

      emailRedirectTo: `${window.location.origin}/`,
    },
  });

  if (error) {
    throw error;
  }

  // Email confirmation may be disabled in some
  // Supabase project configurations.

  if (data.session) {
    redirectToChat();

    return;
  }

  // Return to signin after successful registration.

  isSignup = false;

  passwordInput.value = "";
  fullName.value = "";

  updateAuthMode();

  showMessage(
    "Check your email to confirm your account, then sign in.",
    "success",
  );
}

// Account signin

async function signin(client, email, password) {
  const { error } = await client.auth.signInWithPassword({
    email,
    password,
  });

  if (error) {
    throw error;
  }

  redirectToChat();
}

// Authentication form submission

async function submitAuthForm(event) {
  event.preventDefault();

  if (isProcessing || isRedirecting || !isInitialized) {
    return;
  }

  if (!authForm.reportValidity()) {
    return;
  }

  const email = emailInput.value.trim();

  const password = passwordInput.value;

  if (isSignup && !fullName.value.trim()) {
    showMessage("Please enter your full name.");

    fullName.focus();

    return;
  }

  if (!email || !password) {
    showMessage("Please enter your email and password.");

    return;
  }

  if (isSignup && password.length < 8) {
    showMessage("Password must contain at least 8 characters.");

    passwordInput.focus();

    return;
  }

  clearMessage();

  setPasswordVisibility(false);

  setProcessing(true);

  try {
    const client = await getAuthClient();

    if (isSignup) {
      await signup(client, email, password);
    } else {
      await signin(client, email, password);
    }
  } catch (error) {
    showMessage(error.message || "Authentication failed. Please try again.");
  } finally {
    if (!isRedirecting) {
      setProcessing(false);
    }
  }
}

// Initialize authentication page

async function initializeAuthPage() {
  updateAuthMode({
    animate: false,
  });

  updateControls();

  try {
    await getAuthClient();

    isInitialized = true;

    updateControls();
  } catch (error) {
    isInitialized = false;

    updateControls();

    showMessage(
      error.message ||
        "Unable to initialize authentication. Please refresh the page.",
    );
  }
}

// Event listeners

toggleAuth.addEventListener("click", switchAuthMode);

passwordToggle.addEventListener("click", togglePasswordVisibility);

authForm.addEventListener("submit", submitAuthForm);

// Clear previous validation messages
// when the user edits the form.

authForm.addEventListener("input", () => {
  if (!isProcessing && authMessage.classList.contains("error")) {
    clearMessage();
  }
});

// Application entry point

initializeAuthPage();
