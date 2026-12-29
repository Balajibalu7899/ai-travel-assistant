"use strict";

(() => {
  const STORAGE_KEY = "travelassist:theme";

  const root = document.documentElement;

  const systemTheme = window.matchMedia("(prefers-color-scheme: dark)");

  const SUN_ICON = `
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="1.8"
      stroke-linecap="round"
      stroke-linejoin="round"
      aria-hidden="true"
    >
      <circle cx="12" cy="12" r="4"></circle>

      <path d="
        M12 2v2
        M12 20v2
        M4.93 4.93l1.42 1.42
        M17.65 17.65l1.42 1.42
        M2 12h2
        M20 12h2
        M4.93 19.07l1.42-1.42
        M17.65 6.35l1.42-1.42
      "></path>
    </svg>
  `;

  const MOON_ICON = `
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="1.8"
      stroke-linecap="round"
      stroke-linejoin="round"
      aria-hidden="true"
    >
      <path d="
        M20.9 13.35
        A9 9 0 0 1 10.65 3.1
        A9 9 0 1 0 20.9 13.35
        Z
      "></path>
    </svg>
  `;

  function isValidTheme(theme) {
    return theme === "light" || theme === "dark";
  }

  function getStoredTheme() {
    try {
      const theme = localStorage.getItem(STORAGE_KEY);

      return isValidTheme(theme) ? theme : null;
    } catch {
      return null;
    }
  }

  function storeTheme(theme) {
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch {
      // Theme switching remains available without storage.
    }
  }

  function getSystemTheme() {
    return systemTheme.matches ? "dark" : "light";
  }

  function getCurrentTheme() {
    const theme = root.dataset.theme;

    return isValidTheme(theme) ? theme : getSystemTheme();
  }

  function updateThemeControls() {
    const theme = getCurrentTheme();

    const isDark = theme === "dark";

    const nextTheme = isDark ? "light" : "dark";

    const label = `Switch to ${nextTheme} mode`;

    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.innerHTML = isDark ? SUN_ICON : MOON_ICON;

      button.setAttribute("aria-label", label);
      button.setAttribute("title", label);

      button.setAttribute("aria-pressed", String(isDark));

      button.dataset.currentTheme = theme;
    });
  }

  function applyTheme(theme, { persist = false, animate = false } = {}) {
    if (!isValidTheme(theme)) {
      return;
    }

    if (animate) {
      root.classList.add("theme-ready");
    }

    root.dataset.theme = theme;

    if (persist) {
      storeTheme(theme);
    }

    updateThemeControls();
  }

  function toggleTheme() {
    const nextTheme = getCurrentTheme() === "dark" ? "light" : "dark";

    applyTheme(nextTheme, {
      persist: true,
      animate: true,
    });
  }

  function initializeThemeControls() {
    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.addEventListener("click", toggleTheme);
    });

    updateThemeControls();

    requestAnimationFrame(() => {
      root.classList.add("theme-ready");
    });
  }

  // Apply the theme before the page is rendered.

  applyTheme(getStoredTheme() || getSystemTheme());

  // Initialize buttons after HTML parsing.

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeThemeControls, {
      once: true,
    });
  } else {
    initializeThemeControls();
  }

  // Follow system changes when no explicit preference exists.

  systemTheme.addEventListener("change", () => {
    if (!getStoredTheme()) {
      applyTheme(getSystemTheme(), {
        animate: true,
      });
    }
  });

  // Synchronize theme changes across browser tabs.

  window.addEventListener("storage", (event) => {
    if (event.key !== STORAGE_KEY && event.key !== null) {
      return;
    }

    applyTheme(getStoredTheme() || getSystemTheme(), { animate: true });
  });
})();
