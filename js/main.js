/* Muhammad Zain — portfolio interactions
   Kept deliberately simple and quiet: a reading-progress bar,
   gentle scroll reveals, and animated counters. No gimmicks. */
(function () {
  "use strict";

  var header = document.querySelector("header.nav");
  var progress = document.querySelector(".progress");
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Footer year */
  document.querySelectorAll(".yr").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* Nav state + reading progress */
  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    if (header) header.classList.toggle("scrolled", y > 12);
    if (progress) {
      var limit = document.documentElement.scrollHeight - window.innerHeight;
      var pct = limit > 0 ? (y / limit) * 100 : 0;
      progress.style.width = pct + "%";
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Mobile menu */
  var burger = document.querySelector(".burger");
  if (burger && header) {
    burger.addEventListener("click", function () {
      header.classList.toggle("open");
    });
    header.querySelectorAll(".nav-links a").forEach(function (a) {
      a.addEventListener("click", function () {
        header.classList.remove("open");
      });
    });
  }

  /* Scroll reveal */
  var revealEls = document.querySelectorAll(".reveal");
  revealEls.forEach(function (el) {
    if (el.dataset.delay) el.style.transitionDelay = el.dataset.delay + "ms";
  });
  if (reduced || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          revealObs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { revealObs.observe(el); });
  }

  /* Animated counters */
  function animateCount(el) {
    var target = parseFloat(el.dataset.count || "0");
    var suffix = el.dataset.suffix || "";
    if (reduced) { el.textContent = target + suffix; return; }
    var start = null, dur = 1200;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(target * eased) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window && !reduced) {
    var countObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCount(entry.target);
          countObs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { countObs.observe(el); });
  } else {
    counters.forEach(animateCount);
  }
})();

/* Contact form + gallery -> Supabase (free backend). Graceful WhatsApp
   fallback until supabase-config.js is filled in. */
(function () {
  var CFG = window.SUPABASE_CONFIG || {};
  var SB_URL = (CFG.url || "").replace(/\/$/, "");
  var ANON = CFG.anonKey || "";
  var configured = !!(SB_URL && ANON && SB_URL.indexOf("YOUR") === -1);
  function sbHeaders() {
    return { "apikey": ANON, "Authorization": "Bearer " + ANON, "Content-Type": "application/json" };
  }

  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var st = document.getElementById("form-status");
      st.className = "form-status";
      var fd = new FormData(form);
      var data = {
        name: (fd.get("name") || "").trim(),
        contact: (fd.get("contact") || "").trim(),
        service: fd.get("service") || "",
        message: (fd.get("message") || "").trim()
      };
      if (!data.name || !data.contact || !data.message) {
        st.textContent = "Please fill name, contact number/email, and your message.";
        st.classList.add("err");
        return;
      }
      if (!configured) {
        st.textContent = "Form jald live hoga \u2014 abhi ke liye WhatsApp par message kar dein: 0303 9459240";
        st.classList.add("err");
        return;
      }
      st.textContent = "Sending...";
      fetch(SB_URL + "/rest/v1/messages", {
        method: "POST",
        headers: sbHeaders(),
        body: JSON.stringify(data)
      }).then(function (r) {
        if (!r.ok) throw new Error("bad response");
        st.textContent = "Message mil gaya! Main jald reply karunga. Shukriya.";
        st.classList.add("ok");
        form.reset();
      }).catch(function () {
        st.textContent = "Message nahi gaya \u2014 please WhatsApp par bhej dein: 0303 9459240";
        st.classList.add("err");
      });
    });
  }

  if (!configured) return;
  document.querySelectorAll(".dynamic-section").forEach(function (sec) {
    var cat = sec.getAttribute("data-category");
    var grid = sec.querySelector(".dynamic-gallery");
    if (!grid) return;
    fetch(SB_URL + "/rest/v1/gallery?select=*&category=eq." + encodeURIComponent(cat) + "&order=id.desc", { headers: sbHeaders() })
      .then(function (r) { return r.json(); })
      .then(function (items) {
        if (!items || !items.length) return;
        items.forEach(function (it) {
          var card = document.createElement("div");
          card.className = "work";
          var img = document.createElement("img");
          img.src = it.image;
          img.alt = it.title;
          img.loading = "lazy";
          var badge = document.createElement("span");
          badge.className = "badge";
          badge.textContent = it.category;
          var cap = document.createElement("div");
          cap.className = "cap";
          var h = document.createElement("h4");
          h.textContent = it.title;
          var s = document.createElement("span");
          s.textContent = "Fresh from the studio";
          cap.appendChild(h);
          cap.appendChild(s);
          card.appendChild(img);
          card.appendChild(badge);
          card.appendChild(cap);
          grid.appendChild(card);
        });
        sec.hidden = false;
      })
      .catch(function () { /* offline / not configured - section stays hidden */ });
  });
})();
