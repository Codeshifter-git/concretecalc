// concretecalc. - site motion + shell behavior (2026-12-11).
// Vanilla JS only. Reveal on scroll, FAQ accordion, sticky feature-card
// scale, mobile nav, back-to-top, unit converter, footer year.
// Content stays visible if this file fails: reveal/accordion hiding is
// gated behind html.js, and a safety timeout reveals everything.
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // --- footer year ---
  var yearEl = document.getElementById("current-year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // --- mobile nav ---
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".mobile-nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // --- scroll reveal ---
  var revealEls = Array.prototype.slice.call(document.querySelectorAll("[data-reveal]"));
  function revealAll() { revealEls.forEach(function (el) { el.classList.add("in"); }); }
  if (reduce || !("IntersectionObserver" in window)) {
    revealAll();
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
    setTimeout(revealAll, 4000); // safety: never leave content hidden
  }

  // --- FAQ accordion (smooth height, first item ships open) ---
  document.querySelectorAll(".faq-item").forEach(function (item) {
    var btn = item.querySelector(".faq-q");
    var panel = item.querySelector(".faq-a");
    if (!btn || !panel) return;
    btn.addEventListener("click", function () {
      var open = item.classList.contains("open");
      if (open) {
        panel.style.height = panel.scrollHeight + "px";
        requestAnimationFrame(function () { panel.style.height = "0px"; });
        item.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
      } else {
        item.classList.add("open");
        btn.setAttribute("aria-expanded", "true");
        panel.style.height = panel.scrollHeight + "px";
        panel.addEventListener("transitionend", function done() {
          if (item.classList.contains("open")) panel.style.height = "auto";
          panel.removeEventListener("transitionend", done);
        });
      }
    });
  });

  // --- sticky feature cards: covered card scales down slightly ---
  var cards = Array.prototype.slice.call(document.querySelectorAll(".feature-card"));
  if (cards.length && !reduce) {
    var ticking = false;
    function updateCards() {
      ticking = false;
      cards.forEach(function (card, i) {
        var next = cards[i + 1];
        if (!next) { card.style.transform = ""; return; }
        var top = parseFloat(getComputedStyle(card).top) || 104;
        var nextTop = next.getBoundingClientRect().top;
        var cardBottom = top + card.offsetHeight;
        var covered = Math.min(1, Math.max(0, (cardBottom - nextTop) / card.offsetHeight));
        var scale = 1 - covered * 0.04;
        card.style.transform = covered > 0 ? "scale(" + scale.toFixed(4) + ")" : "";
      });
    }
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(updateCards); }
    }, { passive: true });
    window.addEventListener("resize", updateCards);
    updateCards();
  }

  // --- back to top ---
  var btn = document.getElementById("back-to-top");
  if (btn) {
    var footer = document.querySelector(".site-footer");
    var ticking2 = false;
    function updateBtn() {
      ticking2 = false;
      btn.classList.toggle("is-visible", window.scrollY > 500);
      if (footer) {
        var lift = Math.max(22, window.innerHeight - footer.getBoundingClientRect().top + 22);
        btn.style.bottom = lift + "px";
      }
    }
    window.addEventListener("scroll", function () {
      if (!ticking2) { ticking2 = true; requestAnimationFrame(updateBtn); }
    }, { passive: true });
    window.addEventListener("resize", updateBtn);
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    });
    updateBtn();
  }

  // --- quick unit converter (homepage) ---
  var valueEl = document.getElementById("uc-value");
  var fromEl = document.getElementById("uc-from");
  var toEl = document.getElementById("uc-to");
  var resultEl = document.getElementById("uc-result");
  var swapEl = document.getElementById("uc-swap");
  if (valueEl && fromEl && toEl && resultEl) {
    var LABELS = { ft: "ft", in: "in", yd: "yd", m: "m", cm: "cm", mm: "mm", ft3: "ft³", yd3: "yd³", m3: "m³", lb: "lb", kg: "kg" };
    var CATEGORY = { ft: "length", in: "length", yd: "length", m: "length", cm: "length", mm: "length", ft3: "volume", yd3: "volume", m3: "volume", lb: "weight", kg: "weight" };
    var FACTOR = { ft: 1, in: 1 / 12, yd: 3, m: 3.28084, cm: 0.0328084, mm: 0.00328084, ft3: 1, yd3: 27, m3: 35.3147, lb: 1, kg: 2.20462 };
    var FIRST = { length: "ft", volume: "ft3", weight: "lb" };
    function fmt(v) { return String(parseFloat(v.toPrecision(4))); }
    function updateUc() {
      var v = parseFloat(valueEl.value);
      if (isNaN(v)) { resultEl.textContent = "Type a number to convert."; resultEl.classList.add("is-error"); return; }
      if (CATEGORY[fromEl.value] !== CATEGORY[toEl.value]) {
        resultEl.textContent = "Pick units from the same group.";
        resultEl.classList.add("is-error");
        return;
      }
      resultEl.classList.remove("is-error");
      var out = v * FACTOR[fromEl.value] / FACTOR[toEl.value];
      resultEl.textContent = fmt(v) + " " + LABELS[fromEl.value] + " = " + fmt(out) + " " + LABELS[toEl.value];
    }
    fromEl.addEventListener("change", function () {
      if (CATEGORY[toEl.value] !== CATEGORY[fromEl.value]) toEl.value = FIRST[CATEGORY[fromEl.value]];
      updateUc();
    });
    toEl.addEventListener("change", updateUc);
    valueEl.addEventListener("input", updateUc);
    if (swapEl) swapEl.addEventListener("click", function () {
      var tmp = fromEl.value; fromEl.value = toEl.value; toEl.value = tmp; updateUc();
    });
    document.querySelectorAll(".uc-chips .preset-chip").forEach(function (chip) {
      chip.addEventListener("click", function () {
        valueEl.value = chip.getAttribute("data-value");
        fromEl.value = chip.getAttribute("data-from");
        toEl.value = chip.getAttribute("data-to");
        updateUc();
      });
    });
    updateUc();
  }
})();
