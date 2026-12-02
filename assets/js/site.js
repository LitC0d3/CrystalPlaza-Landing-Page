/* Crystal Plaza site behaviour. Everything degrades to plain links and a plain form without JS. */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("js");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- Instagram feed ----
     Paste a JSON feed URL here to show the latest posts automatically
     (for example a Behold.so feed URL, or an Instagram Graph API /me/media URL with its access token).
     While empty, the "On Instagram" strip shows photographs from the site and links to the profile. */
  var INSTAGRAM_FEED = "";

  /* ---- Preloader (first page of a visit) and cover entrance ---- */
  (function () {
    var start = performance.now();
    function ready() {
      if (!root.classList.contains("is-loading")) { root.classList.add("is-ready"); return; }
      var wait = Math.max(0, 2500 - (performance.now() - start));
      setTimeout(function () {
        root.classList.add("is-leaving");
        try { sessionStorage.setItem("cp-seen", "1"); } catch (e) {}
        setTimeout(function () { root.classList.add("is-ready"); }, 250);
        setTimeout(function () { root.classList.remove("is-loading", "is-leaving"); }, 1050);
      }, wait);
    }
    var cover = document.querySelector(".cover__photo");
    function whenFonts() { (document.fonts ? document.fonts.ready : Promise.resolve()).then(ready); }
    if (cover && !cover.complete) { cover.addEventListener("load", whenFonts, { once: true }); cover.addEventListener("error", whenFonts, { once: true }); }
    else whenFonts();
  })();

  /* ---- Inquiry endpoint ----
     Set this to a form service URL (e.g. https://formspree.io/f/xxxx) to receive inquiries directly.
     While empty, the form opens a pre-filled email to the events team instead. */
  var FORM_ENDPOINT = "";
  var EVENTS_EMAIL = "events@crystalplaza.com";

  /* ---- Mobile drawer ---- */
  var drawer = document.getElementById("drawer");
  var opener = document.querySelector("[data-open-menu]");
  if (drawer && opener) {
    var closer = drawer.querySelector("[data-close-menu]");
    var lastFocus = null;
    function openMenu() {
      lastFocus = document.activeElement;
      drawer.classList.add("is-open");
      drawer.removeAttribute("inert");
      drawer.setAttribute("aria-hidden", "false");
      opener.setAttribute("aria-expanded", "true");
      document.body.style.overflow = "hidden";
      closer.focus();
    }
    function closeMenu() {
      drawer.classList.remove("is-open");
      drawer.setAttribute("inert", "");
      drawer.setAttribute("aria-hidden", "true");
      opener.setAttribute("aria-expanded", "false");
      document.body.style.overflow = "";
      if (lastFocus) lastFocus.focus();
    }
    opener.addEventListener("click", openMenu);
    closer.addEventListener("click", closeMenu);
    drawer.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeMenu();
      if (e.key === "Tab") {
        var f = drawer.querySelectorAll("a,button");
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---- Plate wipe reveal (visible by default; only hidden once JS confirms it can reveal) ---- */
  if ("IntersectionObserver" in window) {
    var wipes = Array.prototype.slice.call(document.querySelectorAll(".wipe"));
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("is-in");
          en.target.classList.remove("is-pending");
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    wipes.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top > window.innerHeight) { el.classList.add("is-pending"); io.observe(el); }
    });
  }

  /* ---- Mobile quick-contact bar: appears once the visitor scrolls past the first screen ---- */
  if (document.querySelector(".actionbar")) {
    var barOn = false;
    var onScroll = function () {
      var on = window.scrollY > window.innerHeight * 0.6;
      if (on !== barOn) { barOn = on; root.classList.toggle("show-bar", on); }
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---- Soft rise for headings, ledes and photographs below the fold ---- */
  if ("IntersectionObserver" in window) {
    var risers = document.querySelectorAll("main h2.display, main .lede, main .brief, main .tally, .masonry .fig, .ig li, .portfolio .fig, .directory section, .post-card");
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("is-in"); en.target.classList.remove("is-pending"); rio.unobserve(en.target);
      });
    }, { rootMargin: "0px 0px -6% 0px" });
    risers.forEach(function (el) {
      if (el.closest(".cover") || el.closest(".wipe")) return;
      el.classList.add("rise");
      var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      if (el.matches(".masonry .fig, .ig li, .brief, .post-card")) el.style.setProperty("--d", (sib % 4) * 0.08 + "s");
      if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("is-pending"); rio.observe(el); }
    });
  }

  /* ---- Instagram: replace the fallback tiles with the latest posts when a feed is set ---- */
  if (INSTAGRAM_FEED) {
    document.querySelectorAll("[data-ig]").forEach(function (list) {
      var count = +list.getAttribute("data-count") || 6;
      fetch(INSTAGRAM_FEED).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) {
        var posts = (j.posts || j.data || j || []).slice(0, count);
        if (!posts.length) return;
        var frag = document.createDocumentFragment();
        posts.forEach(function (p) {
          var src = (p.sizes && p.sizes.medium && p.sizes.medium.mediaUrl) || p.thumbnailUrl || p.thumbnail_url || p.mediaUrl || p.media_url;
          if (!src) return;
          var li = document.createElement("li"), a = document.createElement("a"), img = document.createElement("img");
          a.href = /^https:\/\/(www\.)?instagram\.com\//.test(p.permalink || "") ? p.permalink : "https://www.instagram.com/crystalplaza/";
          a.target = "_blank"; a.rel = "noopener";
          img.src = src; img.loading = "lazy"; img.width = 600; img.height = 600;
          img.alt = String(p.prunedCaption || p.caption || "A recent post from Crystal Plaza on Instagram").slice(0, 140);
          a.appendChild(img); li.appendChild(a); frag.appendChild(li);
        });
        if (frag.childNodes.length) { list.innerHTML = ""; list.appendChild(frag); }
      }).catch(function () { /* keep the fallback tiles */ });
    });
  }

  /* ---- Story slider: native scroll-snap, plus arrows, keys, mouse drag, counter and progress ---- */
  document.querySelectorAll("[data-story]").forEach(function (root) {
    var track = root.querySelector(".story__track");
    var slides = Array.prototype.slice.call(track.querySelectorAll(".story__slide"));
    var btns = root.querySelectorAll(".story__btn");
    var count = root.querySelector(".story__count b");
    var bar = root.querySelector(".story__bar span");
    var active = 0;
    function nearest() {
      var x = track.scrollLeft, best = 0, d = Infinity;
      slides.forEach(function (s, i) { var dd = Math.abs(s.offsetLeft - track.offsetLeft - parseFloat(getComputedStyle(track).paddingLeft) - x); if (dd < d) { d = dd; best = i; } });
      return best;
    }
    function mark(i) {
      active = i;
      slides.forEach(function (s, k) { s.classList.toggle("is-active", k === i); });
      count.textContent = String(i + 1).padStart(2, "0");
      bar.style.transform = "scaleX(" + (i + 1) / slides.length + ")";
      btns[0].setAttribute("aria-disabled", i === 0 ? "true" : "false");
      btns[1].setAttribute("aria-disabled", i === slides.length - 1 ? "true" : "false");
    }
    function go(i) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      var left = slides[i].offsetLeft - track.offsetLeft - parseFloat(getComputedStyle(track).paddingLeft);
      track.scrollTo({ left: left, behavior: reduce ? "auto" : "smooth" });
      mark(i);
    }
    btns.forEach(function (b) { b.addEventListener("click", function () { go(active + (+b.getAttribute("data-dir"))); }); });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(active + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(active - 1); }
    });
    var t; track.addEventListener("scroll", function () { clearTimeout(t); t = setTimeout(function () { if (!track.classList.contains("is-dragging")) mark(nearest()); }, 80); }, { passive: true });
    // mouse drag (touch already swipes natively)
    var down = false, sx = 0, sl = 0, moved = false;
    track.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; });
    window.addEventListener("pointermove", function (e) { if (!down) return; var dx = e.clientX - sx; if (Math.abs(dx) > 4) { moved = true; track.classList.add("is-dragging"); } track.scrollLeft = sl - dx; });
    window.addEventListener("pointerup", function (e) {
      if (!down) return; down = false;
      if (!moved) return;
      track.classList.remove("is-dragging");
      var dx = e.clientX - sx, i = nearest();
      if (Math.abs(dx) > 60 && i === active) i = active + (dx < 0 ? 1 : -1);
      go(i);
    });
    track.addEventListener("click", function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    mark(0);
  });

  /* ---- Room opener: slow crossfade with pause ---- */
  document.querySelectorAll("[data-fader]").forEach(function (fig) {
    var imgs = Array.prototype.slice.call(fig.querySelectorAll(":scope > img"));
    if (imgs.length < 2) return;
    var count = fig.querySelector(".fader__count b");
    var pauseBtn = fig.querySelector(".fader__pause");
    var i = 0, timer = null, paused = false, hold = false;
    function show(n) {
      n = (n + imgs.length) % imgs.length;
      if (n === i) return;
      var old = imgs[i];
      old.style.transform = getComputedStyle(old).transform;   // freeze the slow zoom where it is
      old.classList.remove("is-on");
      setTimeout(function () { old.style.transform = ""; }, 1900);
      imgs[n].classList.add("is-on");
      i = n;
      count.textContent = String(n + 1).padStart(2, "0");
    }
    function tick() { if (!paused && !hold && !document.hidden) show(i + 1); }
    function start() { clearInterval(timer); timer = setInterval(tick, 6000); }
    fig.querySelectorAll("[data-fade]").forEach(function (b) { b.addEventListener("click", function () { show(i + (+b.getAttribute("data-fade"))); start(); }); });
    pauseBtn.addEventListener("click", function () {
      paused = !paused;
      pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
      pauseBtn.setAttribute("aria-label", paused ? "Play slideshow" : "Pause slideshow");
    });
    fig.addEventListener("mouseenter", function () { hold = true; });
    fig.addEventListener("mouseleave", function () { hold = false; });
    fig.addEventListener("focusin", function () { hold = true; });
    fig.addEventListener("focusout", function () { hold = false; });
    start();
  });

  /* ---- Contents spread: numbered rooms swap the plate ---- */
  document.querySelectorAll("[data-contents]").forEach(function (root) {
    var items = root.querySelectorAll(".citem");
    var figs = root.querySelectorAll(".contents__plate figure");
    var current = 0;
    function show(i) {
      if (i === current) return;
      figs.forEach(function (f) { f.classList.remove("was-shown"); });
      figs[current].classList.remove("is-shown");
      figs[current].classList.add("was-shown");
      figs[i].classList.add("is-shown");
      items[current].classList.remove("is-active");
      items[i].classList.add("is-active");
      current = i;
    }
    items.forEach(function (it, i) {
      var a = it.querySelector("a");
      a.addEventListener("mouseenter", function () { show(i); });
      a.addEventListener("focus", function () { show(i); });
    });
  });

  /* ---- Lightbox ---- */
  var lb = document.getElementById("lightbox");
  if (lb) {
    var triggers = Array.prototype.slice.call(document.querySelectorAll("[data-lb]"));
    var lbImg = document.createElement("img"); lb.querySelector(".lb__img").appendChild(lbImg);
    var lbCap = lb.querySelector(".lb__cap");
    var lbCount = lb.querySelector(".lb__count");
    var idx = 0, back = null;
    function render() {
      var t = triggers[idx];
      lbImg.src = t.getAttribute("data-lb");
      lbImg.alt = t.querySelector("img").alt;
      lbCap.textContent = t.getAttribute("data-cap") || "";
      lbCount.textContent = (idx + 1) + " / " + triggers.length;
    }
    function open(i) { back = document.activeElement; idx = i; render(); lb.classList.add("is-open"); lb.setAttribute("aria-hidden", "false"); document.body.style.overflow = "hidden"; lb.querySelector(".lb__close").focus(); }
    function close() { lb.classList.remove("is-open"); lb.setAttribute("aria-hidden", "true"); document.body.style.overflow = ""; if (back) back.focus(); }
    function step(d) { idx = (idx + d + triggers.length) % triggers.length; render(); }
    triggers.forEach(function (t, i) { t.addEventListener("click", function () { open(i); }); });
    lb.querySelector(".lb__close").addEventListener("click", close);
    lb.querySelector(".lb__prev").addEventListener("click", function () { step(-1); });
    lb.querySelector(".lb__next").addEventListener("click", function () { step(1); });
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target.classList.contains("lb__img")) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") step(-1);
      if (e.key === "ArrowRight") step(1);
      if (e.key === "Tab") {
        var f = lb.querySelectorAll("button"); var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); sx = null; });
  }

  /* ---- Vendor directory filter ---- */
  var filter = document.querySelector("[data-dir-filter]");
  if (filter) {
    var sections = document.querySelectorAll(".directory section");
    filter.addEventListener("click", function (e) {
      var b = e.target.closest(".chip"); if (!b) return;
      filter.querySelectorAll(".chip").forEach(function (c) { c.setAttribute("aria-pressed", c === b ? "true" : "false"); });
      var cat = b.getAttribute("data-cat");
      sections.forEach(function (s) { s.hidden = cat !== "all" && s.getAttribute("data-cat") !== cat; });
    });
  }

  /* ---- Cover strip: upcoming months ---- */
  document.querySelectorAll("[data-months]").forEach(function (sel) {
    var d = new Date(); d.setDate(1);
    for (var i = 1; i <= 24; i++) {
      d.setMonth(d.getMonth() + 1);
      var o = document.createElement("option");
      o.value = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0");
      o.textContent = d.toLocaleString("en-US", { month: "long", year: "numeric" });
      sel.appendChild(o);
    }
  });

  /* ---- Inquiry form ---- */
  var form = document.getElementById("inquiry");
  if (form) {
    var q = new URLSearchParams(location.search);
    function setRadio(name, val) {
      if (!val) return;
      var r = form.querySelector('input[name="' + name + '"][value="' + CSS.escape(val) + '"]');
      if (r) { r.checked = true; r.dispatchEvent(new Event("change", { bubbles: true })); }
    }
    setRadio("event_type", q.get("type"));
    if (q.get("guests")) { var g = form.elements.guests; if ([].some.call(g.options, function (o) { return o.value === q.get("guests"); })) g.value = q.get("guests"); }
    if (q.get("month")) { setRadio("has_date", "Yes"); }

    function toggleReveal() {
      form.querySelectorAll("[data-reveal]").forEach(function (box) {
        var spec = box.getAttribute("data-reveal").split("=");
        var checked = form.querySelector('input[name="' + spec[0] + '"]:checked');
        var on = !!checked && checked.value === spec[1];
        box.hidden = !on;
        box.querySelectorAll("input,textarea").forEach(function (el) { if (el.hasAttribute("data-req")) el.required = on; });
      });
    }
    form.addEventListener("change", toggleReveal);
    toggleReveal();
    if (q.get("month")) {
      var flex = form.elements.date_notes; var dt = form.elements.event_date;
      var m = q.get("month"); // YYYY-MM
      if (dt && /^\d{4}-\d{2}$/.test(m)) dt.value = m + "-01";
      if (flex && !flex.value) flex.value = "";
    }

    function fieldOf(el) { return el.closest(".field, fieldset"); }
    function validate() {
      var ok = true, firstBad = null;
      form.querySelectorAll(".is-invalid").forEach(function (f) { f.classList.remove("is-invalid"); });
      form.querySelectorAll("input,select,textarea").forEach(function (el) {
        if (el.closest("[hidden]")) return;
        if (el.type === "radio") return;
        if (!el.checkValidity()) { ok = false; var f = fieldOf(el); f.classList.add("is-invalid"); el.setAttribute("aria-invalid", "true"); firstBad = firstBad || el; }
        else el.removeAttribute("aria-invalid");
      });
      form.querySelectorAll("fieldset[data-required]").forEach(function (fs) {
        if (fs.closest("[hidden]")) return;
        if (!fs.querySelector("input:checked")) { ok = false; fs.classList.add("is-invalid"); firstBad = firstBad || fs.querySelector("input"); }
      });
      if (firstBad) firstBad.focus();
      return ok;
    }
    form.addEventListener("input", function (e) { var f = fieldOf(e.target); if (f && f.classList.contains("is-invalid") && e.target.checkValidity()) f.classList.remove("is-invalid"); });
    form.addEventListener("change", function (e) { var fs = e.target.closest("fieldset[data-required]"); if (fs && fs.querySelector("input:checked")) fs.classList.remove("is-invalid"); });

    var status = form.querySelector(".form__status");
    var done = document.getElementById("inquiry-done");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.textContent = "";
      if (!validate()) { status.textContent = "Please complete the highlighted fields."; return; }
      var data = new FormData(form);
      var lines = [];
      data.forEach(function (v, k) { if (String(v).trim()) lines.push(form.querySelector('[name="' + k + '"]').getAttribute("data-label") + ": " + v); });
      var btn = form.querySelector('button[type="submit"]');
      function finish() { form.hidden = true; done.hidden = false; done.focus(); window.scrollTo({ top: done.getBoundingClientRect().top + window.scrollY - 120, behavior: reduce ? "auto" : "smooth" }); }
      if (FORM_ENDPOINT) {
        btn.disabled = true; btn.querySelector("span").textContent = "Sending…";
        fetch(FORM_ENDPOINT, { method: "POST", body: data, headers: { Accept: "application/json" } })
          .then(function (r) { if (!r.ok) throw new Error(r.status); finish(); })
          .catch(function () { btn.disabled = false; btn.querySelector("span").textContent = "Send inquiry"; status.textContent = "We couldn't send your inquiry. Please try again, or call (973) 992-8100."; });
      } else {
        var name = (data.get("first_name") || "") + " " + (data.get("last_name") || "");
        var subject = "Event inquiry: " + (data.get("event_type") || "Event") + " — " + name.trim();
        location.href = "mailto:" + EVENTS_EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
        finish();
      }
    });
  }
})();
