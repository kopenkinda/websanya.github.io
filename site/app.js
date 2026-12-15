(function () {
  "use strict";

  var themePref = "system";

  function readStorage(key) {
    try {
      return localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function writeStorage(key, val) {
    try {
      localStorage.setItem(key, val);
    } catch (e) {
      // Ignore storage failures in private browsing.
    }
  }

  function applyTheme(pref, persist) {
    themePref = (pref === "light" || pref === "dark" || pref === "system") ? pref : "system";
    var dark = themePref === "dark" || (themePref === "system" && window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
    var resolved = dark ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", resolved);
    document.documentElement.setAttribute("data-theme-pref", themePref);
    document.documentElement.style.colorScheme = resolved;

    var meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", dark ? "#141122" : "#f4ede0");

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-theme-btn") === themePref ? "true" : "false");
    });

    if (persist) {
      writeStorage("websanya-hub-theme", themePref);
    }
  }

  function init() {
    var pageLang = document.documentElement.lang === "ru" ? "ru" : "en";
    var params = new URLSearchParams(window.location.search);
    var urlLang = params.get("lang");
    if (urlLang === "ru" && pageLang !== "ru") {
      window.location.replace("ru/" + (window.location.hash || ""));
      return;
    }
    if (urlLang === "en" && pageLang === "ru") {
      window.location.replace("../" + (window.location.hash || ""));
      return;
    }

    var urlTheme = params.get("theme");
    var storedTheme = readStorage("websanya-hub-theme");
    var initial = (urlTheme === "light" || urlTheme === "dark" || urlTheme === "system")
      ? urlTheme
      : (storedTheme === "light" || storedTheme === "dark" || storedTheme === "system" ? storedTheme : "system");

    applyTheme(initial, false);

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyTheme(btn.getAttribute("data-theme-btn"), true);
      });
    });

    if (window.matchMedia) {
      var mql = window.matchMedia("(prefers-color-scheme: dark)");
      var onChange = function () {
        if (themePref === "system") applyTheme("system", false);
      };
      if (mql.addEventListener) {
        mql.addEventListener("change", onChange);
      } else if (mql.addListener) {
        mql.addListener(onChange);
      }
    }

    initHeroReel();
  }

  function initHeroReel() {
    var video = document.querySelector("[data-hero-video]");
    var btn = document.querySelector("[data-reel-toggle]");
    if (!video || !btn) return;

    var pauseLabel = btn.getAttribute("data-label-pause") || "Pause";
    var playLabel = btn.getAttribute("data-label-play") || "Play";

    function syncButton() {
      btn.textContent = video.paused ? playLabel : pauseLabel;
    }

    function applyReducedMotion(reduced) {
      if (reduced) {
        video.removeAttribute("autoplay");
        video.pause();
      }
      syncButton();
    }

    if (window.matchMedia) {
      var rmq = window.matchMedia("(prefers-reduced-motion: reduce)");
      applyReducedMotion(rmq.matches);
      var onMotionChange = function (ev) {
        applyReducedMotion(ev.matches);
      };
      if (rmq.addEventListener) {
        rmq.addEventListener("change", onMotionChange);
      } else if (rmq.addListener) {
        rmq.addListener(onMotionChange);
      }
    } else {
      syncButton();
    }

    video.addEventListener("play", syncButton);
    video.addEventListener("pause", syncButton);

    btn.addEventListener("click", function () {
      if (video.paused) {
        var p = video.play();
        if (p && typeof p.catch === "function") {
          p.catch(function () {
            syncButton();
          });
        }
      } else {
        video.pause();
      }
      syncButton();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
