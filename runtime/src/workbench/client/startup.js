(() => {
  const root = document.documentElement;
  const requestedLocale = new URLSearchParams(location.search).get("lang");
  root.lang = requestedLocale === "zh" ? "zh" : "en";
  try {
    root.dataset.theme = sessionStorage.getItem("c2i-theme") === "dark" ? "dark" : "light";
    root.lang = (sessionStorage.getItem("c2i-locale") ?? requestedLocale) === "zh" ? "zh" : "en";
  } catch {
    // The default appearance remains usable when browser storage is unavailable.
  }
})();
