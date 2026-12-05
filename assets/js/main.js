/* The Morning Mist — site scripts (no dependencies) */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var cfg = window.TMM_CONFIG || { email: "info@themorningmist.com", endpoints: {} };

  /* Header: solid after scrolling, mobile nav */
  var header = $(".site-header");
  function onScroll() {
    if (!header || header.classList.contains("always-solid")) return;
    header.classList.toggle("is-solid", window.scrollY > 40);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
  var toggle = $(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        header.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* Reveal on scroll */
  var rev = $$(".reveal");
  if ("IntersectionObserver" in window && rev.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add("in"); }); }

  /* Missing image safety: keep layout, hide the broken-image icon */
  $$("img").forEach(function (img) {
    img.addEventListener("error", function () { img.setAttribute("data-missing", ""); });
  });

  /* Year */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* Lightbox */
  var lb, lbImg, lbCap, lbCount, items = [], idx = 0, lastFocus = null;
  function buildLb() {
    lb = document.createElement("div");
    lb.className = "lb";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", "Photo viewer");
    lb.innerHTML = '<span class="lb-count"></span>' +
      '<button class="lb-close" aria-label="Close">&times;</button>' +
      '<button class="lb-prev" aria-label="Previous photo">&#8249;</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lb-next" aria-label="Next photo">&#8250;</button>';
    document.body.appendChild(lb);
    lbImg = $("img", lb); lbCap = $("figcaption", lb); lbCount = $(".lb-count", lb);
    $(".lb-close", lb).addEventListener("click", closeLb);
    $(".lb-prev", lb).addEventListener("click", function () { show(idx - 1); });
    $(".lb-next", lb).addEventListener("click", function () { show(idx + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") closeLb();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
      sx = null;
    });
  }
  function show(i) {
    if (!items.length) return;
    idx = (i + items.length) % items.length;
    var a = items[idx];
    lbImg.src = a.getAttribute("href");
    lbImg.alt = a.getAttribute("data-alt") || "";
    lbCap.textContent = a.getAttribute("data-caption") || "";
    lbCount.textContent = (idx + 1) + " / " + items.length;
  }
  function openLb(list, i) {
    if (!lb) buildLb();
    items = list; lastFocus = document.activeElement;
    lb.classList.add("open"); document.body.style.overflow = "hidden";
    show(i); $(".lb-close", lb).focus();
  }
  function closeLb() {
    lb.classList.remove("open"); document.body.style.overflow = "";
    lbImg.removeAttribute("src");
    if (lastFocus) lastFocus.focus();
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-lb]");
    if (!a) return;
    e.preventDefault();
    var group = a.getAttribute("data-lb");
    var list = $$('a[data-lb="' + group + '"]').filter(function (x) { return x.offsetParent !== null; });
    openLb(list, list.indexOf(a));
  });

  /* Gallery filter chips */
  var chips = $$(".chip[data-filter]");
  if (chips.length) {
    var tiles = $$("[data-group]");
    function applyFilter(f) {
      chips.forEach(function (c) { c.setAttribute("aria-pressed", c.getAttribute("data-filter") === f ? "true" : "false"); });
      tiles.forEach(function (t) { t.hidden = !(f === "all" || t.getAttribute("data-group") === f); });
    }
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var f = c.getAttribute("data-filter");
        applyFilter(f);
        try { history.replaceState(null, "", f === "all" ? location.pathname : "#" + f); } catch (e) {}
      });
    });
    var h = location.hash.replace("#", "");
    if (h && chips.some(function (c) { return c.getAttribute("data-filter") === h; })) applyFilter(h);
  }

  /* Gallery jump bar: highlight the section being viewed */
  var jumpLinks = $$(".jump__list a");
  if (jumpLinks.length && "IntersectionObserver" in window) {
    var secsObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        jumpLinks.forEach(function (a) { a.classList.toggle("active", a.getAttribute("href") === "#" + en.target.id); });
        var act = $(".jump__list a.active");
        if (act && act.scrollIntoView) { try { act.scrollIntoView({ block: "nearest", inline: "center" }); } catch (e) {} }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    $$(".gallery-section").forEach(function (s) { secsObs.observe(s); });
  }

  /* Booking bar (home) -> reservation form (cottages) */
  var bar = $("#bookbar");
  if (bar) {
    var today = new Date().toISOString().slice(0, 10);
    var d = $("input[name=arrival]", bar); if (d) d.min = today;
    bar.addEventListener("submit", function (e) {
      e.preventDefault();
      var p = new URLSearchParams();
      ["arrival", "nights", "room"].forEach(function (n) {
        var el = bar.elements[n]; if (el && el.value) p.set(n, el.value);
      });
      location.href = "cottages.html?" + p.toString() + "#reserve";
    });
  }
  var resForm = $("#reserve-form");
  if (resForm) {
    var q = new URLSearchParams(location.search);
    ["arrival", "nights", "room"].forEach(function (n) {
      var el = resForm.elements[n], v = q.get(n);
      if (el && v) el.value = v;
    });
    var today2 = new Date().toISOString().slice(0, 10);
    if (resForm.elements.arrival) resForm.elements.arrival.min = today2;
    $$("[data-room]").forEach(function (b) {
      b.addEventListener("click", function () {
        var el = resForm.elements.room; if (el) el.value = b.getAttribute("data-room");
      });
    });
  }

  /* Forms: send to endpoint if configured, otherwise open the email app */
  function formToText(form) {
    var lines = [];
    $$("input,select,textarea", form).forEach(function (el) {
      if (!el.name || el.type === "submit" || el.name === "_gotcha" || el.name === "_subject") return;
      var lab = form.querySelector('label[for="' + el.id + '"]');
      var name = lab ? lab.textContent.replace("*", "").trim() : el.name;
      if (el.value) lines.push(name + ": " + el.value);
    });
    return lines.join("\n");
  }
  $$("form[data-endpoint]").forEach(function (form) {
    var kind = form.getAttribute("data-endpoint");
    var status = $(".form-status", form) || (function () {
      var s = document.createElement("div"); s.className = "form-status"; s.setAttribute("role", "status");
      form.appendChild(s); return s;
    })();
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var hp = form.elements._gotcha; if (hp && hp.value) return;
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var url = (cfg.endpoints || {})[kind];
      var subject = form.getAttribute("data-subject") || "Website enquiry";
      var okMsg = form.getAttribute("data-success") || "Thank you! We will be in touch shortly.";
      status.className = "form-status";
      if (url) {
        var btn = $("button[type=submit]", form), old = btn ? btn.textContent : "";
        if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
        var fd = new FormData(form); fd.append("_subject", subject);
        fetch(url, { method: "POST", body: fd, headers: { Accept: "application/json" } })
          .then(function (r) {
            if (!r.ok) throw new Error("bad");
            form.reset(); status.textContent = okMsg; status.className = "form-status ok";
          })
          .catch(function () {
            status.textContent = "Sorry, that did not go through. Please call us or email " + cfg.email + ".";
            status.className = "form-status err";
          })
          .finally(function () { if (btn) { btn.disabled = false; btn.textContent = old; } });
      } else {
        var body = formToText(form);
        location.href = "mailto:" + cfg.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        status.textContent = "Your email app should now open with your details filled in. Just press send.";
        status.className = "form-status ok";
      }
    });
  });
})();
