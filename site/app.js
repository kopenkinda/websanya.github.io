(function () {
  "use strict";

  var themePref = "system";
  var reelWantedPlaying = false;
  var reelPosition = 0;
  var reelChanging = false;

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
    updateReelTheme(resolved);

    var meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", dark ? "#141122" : "#f4ede0");

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-theme-btn") === themePref ? "true" : "false");
    });

    if (persist) {
      writeStorage("websanya-hub-theme", themePref);
    }
  }

  function playReel(video) {
    var result = video.play();
    if (result && typeof result.catch === "function") {
      result.catch(function (error) {
        if (error && error.name === "AbortError") return;
        reelWantedPlaying = false;
        var button = document.querySelector("[data-reel-toggle]");
        if (button) button.textContent = button.getAttribute("data-label-play") || "Play";
      });
    }
  }

  function updateReelTheme(theme) {
    var video = document.querySelector("[data-hero-video]");
    if (!video || video.dataset.videoTheme === theme) return;
    var first = !video.dataset.videoTheme;
    video.dataset.videoTheme = theme;
    video.poster = video.getAttribute("data-poster-" + theme);
    if (first && theme === "light") return;
    if (!reelChanging && Number.isFinite(video.currentTime)) reelPosition = video.currentTime;
    reelChanging = true;
    video.onloadedmetadata = function () {
      if (reelPosition > 0) video.currentTime = Math.min(reelPosition, video.duration || reelPosition);
      reelChanging = false;
      if (reelWantedPlaying) {
        playReel(video);
      }
    };
    video.preload = "metadata";
    video.src = video.getAttribute("data-video-" + theme);
    video.load();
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

    document.documentElement.setAttribute("data-reel-ready", "");
    btn.hidden = false;
    var pauseLabel = btn.getAttribute("data-label-pause") || "Pause";
    var playLabel = btn.getAttribute("data-label-play") || "Play";

    function syncButton() {
      btn.textContent = reelWantedPlaying ? pauseLabel : playLabel;
    }

    function applyReducedMotion(reduced) {
      if (reduced) {
        reelWantedPlaying = false;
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

    var reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    reelWantedPlaying = !reducedMotion;
    if (reelWantedPlaying && !reelChanging) {
      playReel(video);
    }

    syncButton();
    video.addEventListener("play", function () {
      if (!reelChanging && !video.paused) reelWantedPlaying = true;
      syncButton();
    });
    video.addEventListener("pause", function () {
      if (!reelChanging && video.paused) reelWantedPlaying = false;
      syncButton();
    });

    btn.addEventListener("click", function () {
      if (!reelWantedPlaying) {
        reelWantedPlaying = true;
        if (!reelChanging) playReel(video);
      } else {
        reelWantedPlaying = false;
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
