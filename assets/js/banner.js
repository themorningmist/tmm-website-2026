/* Announcement banner. Reads assets/banner_text.txt: empty file = no banner. */
(function () {
  var root = document.documentElement;
  var bannerH = 0;

  function place() {
    var y = window.pageYOffset || 0;
    root.style.setProperty("--hdr-top", Math.max(0, bannerH - y) + "px");
  }

  function build(text) {
    var el = document.createElement("div");
    el.className = "tmm-banner";
    el.setAttribute("role", "region");
    el.setAttribute("aria-label", "Announcement");
    var track = document.createElement("div");
    track.className = "tmm-banner__track";
    for (var i = 0; i < 2; i++) {
      var s = document.createElement("span");
      s.className = "tmm-banner__item";
      s.textContent = text;            // plain text only, never HTML
      if (i) s.setAttribute("aria-hidden", "true");
      track.appendChild(s);
    }
    el.appendChild(track);
    el.addEventListener("click", function () { el.classList.toggle("is-paused"); });   // tap to pause/resume
    document.body.insertBefore(el, document.body.firstChild);
    root.classList.add("has-banner");

    function measure() {
      bannerH = el.offsetHeight;
      root.style.setProperty("--banner-h", bannerH + "px");
      var w = track.firstChild.offsetWidth;                      // one copy of the message
      el.style.setProperty("--banner-dur", Math.max(12, w / 70).toFixed(1) + "s");   // about 70 px per second
      place();
    }
    measure();
    window.addEventListener("resize", measure);
    window.addEventListener("scroll", place, { passive: true });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  }

  fetch("assets/banner_text.txt?t=" + Date.now(), { cache: "no-store" })
    .then(function (r) { return r.ok ? r.text() : ""; })
    .then(function (t) {
      var lines = String(t).replace(/^\uFEFF/, "").split(/\r?\n/)
        .map(function (l) { return l.trim(); })
        .filter(Boolean);
      if (lines.length) build(lines.join("      \u2022      "));
    })
    .catch(function () { /* no file or offline: no banner */ });
})();
