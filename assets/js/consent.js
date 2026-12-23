// Google Tag Manager, and with it Analytics, loads only after the visitor says yes.
(function () {
  var KEY = "eat-consent";
  var banner = document.getElementById("consent");
  var settings = document.getElementById("consent-settings");
  var loaded = false;

  function read() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function load() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
    var script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtm.js?id=GTM-NLSC9RMQ";
    document.head.appendChild(script);
  }

  function removeCookies() {
    var host = location.hostname;
    document.cookie.split(";").forEach(function (cookie) {
      var name = cookie.split("=")[0].trim();
      if (name.indexOf("_ga") !== 0) return;
      ["", "; domain=" + host, "; domain=." + host].forEach(function (domain) {
        document.cookie = name + "=; max-age=0; path=/" + domain;
      });
    });
  }

  function choose(choice) {
    try { localStorage.setItem(KEY, choice); } catch (e) {}
    banner.hidden = true;
    if (choice === "yes") {
      load();
    } else {
      removeCookies();
      // A script that already runs can only be stopped by loading the page again.
      if (loaded) location.reload();
    }
  }

  document.getElementById("consent-yes").addEventListener("click", function () { choose("yes"); });
  document.getElementById("consent-no").addEventListener("click", function () { choose("no"); });
  settings.addEventListener("click", function () { banner.hidden = false; });
  settings.hidden = false;

  var saved = read();
  if (saved === "yes") load();
  else if (saved !== "no") banner.hidden = false;
})();
