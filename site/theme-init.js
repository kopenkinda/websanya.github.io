(function () {
  "use strict";
  try {
    var params = new URLSearchParams(window.location.search);
    var urlTheme = params.get("theme");
    var storedTheme = localStorage.getItem("websanya-hub-theme");
    var pref = (urlTheme === "light" || urlTheme === "dark" || urlTheme === "system")
      ? urlTheme
      : (storedTheme === "light" || storedTheme === "dark" || storedTheme === "system" ? storedTheme : "system");
    var dark = pref === "dark" || (pref === "system" && window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
    var resolved = dark ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", resolved);
    document.documentElement.setAttribute("data-theme-pref", pref);
    document.documentElement.style.colorScheme = resolved;
    var meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", dark ? "#0d0d0f" : "#f2f1ee");
    // This script sits after the stylesheets, so the bundled fonts are declared by now. Loading them
    // here makes Chrome hold the first paint until they are decoded, so text never reflows.
    if (document.fonts) {
      document.fonts.load('1em "Sofia Sans"', "Aя");
      document.fonts.load('900 1em "Sofia Sans Extra Condensed"', "Aя");
    }
  } catch (e) {
    document.documentElement.setAttribute("data-theme", "light");
    document.documentElement.style.colorScheme = "light";
  }
  // app.js sets this flag when an EN/RU link is clicked; the switched page skips its entrance animation.
  try {
    if (sessionStorage.getItem("websanya-hub-lang-switch")) {
      sessionStorage.removeItem("websanya-hub-lang-switch");
      document.documentElement.classList.add("no-entrance");
    }
  } catch (e) {}
})();
