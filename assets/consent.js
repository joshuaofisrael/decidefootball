(function () {
  var STORAGE_KEY = "df_consent_v1";
  var GA_ID = "G-TNS68J7G3M";
  var CF_TOKEN = "9c4f710ff2a04acb99c29039ac218aea";
  var loaded = false;

  function readChoice() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function writeChoice(value) {
    try {
      localStorage.setItem(STORAGE_KEY, value);
    } catch (e) {}
  }

  function gpcReject() {
    try {
      return !!(navigator.globalPrivacyControl || navigator.doNotTrack === "1");
    } catch (e) {
      return false;
    }
  }

  function stripLocation() {
    try {
      return window.location.origin + window.location.pathname;
    } catch (e) {
      return "/";
    }
  }

  function loadAnalytics() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    function gtag() {
      window.dataLayer.push(arguments);
    }
    window.gtag = gtag;
    gtag("consent", "update", {
      ad_storage: "denied",
      analytics_storage: "granted",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
    gtag("js", new Date());
    gtag("config", GA_ID, {
      anonymize_ip: true,
      allow_google_signals: false,
      page_location: stripLocation(),
      page_referrer: document.referrer ? document.referrer.split("?")[0] : undefined
    });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);

    var b = document.createElement("script");
    b.defer = true;
    b.src = "https://static.cloudflareinsights.com/beacon.min.js";
    b.setAttribute("data-cf-beacon", JSON.stringify({ token: CF_TOKEN }));
    document.body.appendChild(b);
  }

  function hideBanner() {
    var el = document.getElementById("df-consent");
    if (el) el.hidden = true;
  }

  function showBanner() {
    var el = document.getElementById("df-consent");
    if (el) el.hidden = false;
  }

  function accept() {
    if (gpcReject()) {
      writeChoice("rejected");
      hideBanner();
      return;
    }
    writeChoice("accepted");
    hideBanner();
    loadAnalytics();
  }

  function reject() {
    writeChoice("rejected");
    hideBanner();
  }

  function openSettings(ev) {
    if (ev) ev.preventDefault();
    showBanner();
  }

  function init() {
    var choice = readChoice();
    if (gpcReject()) {
      writeChoice("rejected");
      choice = "rejected";
    }
    if (choice === "accepted") {
      hideBanner();
      loadAnalytics();
    } else if (choice === "rejected") {
      hideBanner();
    } else {
      showBanner();
    }
    var acceptBtn = document.getElementById("df-consent-accept");
    var rejectBtn = document.getElementById("df-consent-reject");
    var settings = document.getElementById("df-cookie-settings");
    if (acceptBtn) acceptBtn.addEventListener("click", accept);
    if (rejectBtn) rejectBtn.addEventListener("click", reject);
    if (settings) settings.addEventListener("click", openSettings);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
