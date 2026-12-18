(function () {
  "use strict";

  // theme-init.js already resolved the starting theme before first paint; this file wires the
  // Auto / Light / Dark buttons and follows the OS setting while Auto is selected.
  var root = document.documentElement;
  var themePref = root.getAttribute("data-theme-pref") || "system";

  function applyTheme(pref, persist) {
    themePref = (pref === "light" || pref === "dark" || pref === "system") ? pref : "system";
    var dark = themePref === "dark" || (themePref === "system" && window.matchMedia("(prefers-color-scheme: dark)").matches);
    var resolved = dark ? "dark" : "light";
    root.setAttribute("data-theme", resolved);
    root.setAttribute("data-theme-pref", themePref);
    root.style.colorScheme = resolved;

    var meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", dark ? "#0d0d0f" : "#f2f1ee");

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-theme-btn") === themePref ? "true" : "false");
    });

    if (persist) {
      try {
        localStorage.setItem("websanya-hub-theme", themePref);
      } catch (e) {
        // Ignore storage failures in private browsing.
      }
    }
  }

  function init() {
    var pageLang = root.lang === "ru" ? "ru" : "en";
    var urlLang = new URLSearchParams(window.location.search).get("lang");
    if (urlLang === "ru" && pageLang !== "ru") {
      window.location.replace("ru/" + (window.location.hash || ""));
      return;
    }
    if (urlLang === "en" && pageLang === "ru") {
      window.location.replace("../" + (window.location.hash || ""));
      return;
    }

    applyTheme(themePref, false);
    document.querySelectorAll("a[hreflang]").forEach(function (link) {
      link.addEventListener("click", function () {
        try { sessionStorage.setItem("websanya-hub-lang-switch", "1"); } catch (e) {}
      });
    });
    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var pref = btn.getAttribute("data-theme-btn");
        // Cross-fade the theme change where supported (duration lives in styles.css).
        if (document.startViewTransition) document.startViewTransition(function () { applyTheme(pref, true); });
        else applyTheme(pref, true);
      });
    });
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () {
      if (themePref === "system") applyTheme("system", false);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
