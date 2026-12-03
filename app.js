(() => {
  "use strict";
  const doc = document;
  const root = doc.documentElement;
  root.classList.add("js");
  const $ = (s, parent = doc) => parent.querySelector(s);
  const $$ = (s, parent = doc) => [...parent.querySelectorAll(s)];
  const storage = {
    get(key) { try { return localStorage.getItem(`signal17:${key}`); } catch { return null; } },
    set(key, value) { try { localStorage.setItem(`signal17:${key}`, value); } catch { /* Private/offline contexts still work. */ } }
  };
  const localized = (en, zh) => root.dataset.language === "en" ? en : root.dataset.language === "zh" ? zh : `${en} / ${zh}`;
  if (location.protocol === "file:") {
    const originals = JSON.parse($("#local-originals").textContent);
    $$("a[download]").forEach(a => {
      const path = a.getAttribute("href");
      if (!originals[path]) return;
      if (!a.download) a.download = path.split("/").pop();
      a.href = originals[path];
    });
  }

  // One static document, with hash addresses that also work under file://.
  const pages = $$("[data-page]");
  let active = $("#home");
  function titleForPage() {
    const heading = $("h1", active);
    const en = $(".en", heading)?.textContent.replace("beforeyou", "before you") || "";
    const zh = $(".zh", heading)?.textContent || "";
    doc.title = `${localized(en, zh)} — Signal 17`;
  }
  function showLocation(moveFocus = true) {
    const fragment = location.hash.slice(1);
    const target = doc.getElementById(fragment);
    const page = target?.closest("[data-page]") || $("#home");
    if (active !== page) {
      $$("video", active).forEach(v => v.pause());
      active = page;
    }
    pages.forEach(p => p.classList.toggle("active-page", p === page));
    root.classList.toggle("show-reader", page.id !== "home");
    const navKey = page.id === "sources" ? "sources" : page.id === "home" && fragment !== "guide" ? "home" : "guide";
    $$("[data-nav], [data-side]").forEach(a => {
      if (a.dataset.nav === navKey || a.dataset.side === page.id) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    closeLanguages(false);
    titleForPage();
    const deep = target && target !== page && target.closest("[data-page]") === page ? target : null;
    if (moveFocus || fragment) {
      const focusTarget = deep?.id === "guide" ? $("#guide-title") : deep || $("h1", page);
      if (moveFocus && focusTarget) {
        focusTarget.tabIndex = -1;
        focusTarget.focus({ preventScroll: true });
      }
      if (deep) deep.scrollIntoView({ block: "start", behavior: "instant" });
      else window.scrollTo({ top: 0, behavior: "instant" });
    }
  }
  window.addEventListener("hashchange", () => showLocation());
  doc.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    const a = event.target.closest('a[href^="#"]');
    if (!a) return;
    if (a.classList.contains("skip-link")) {
      event.preventDefault();
      const first = $("h1", active);
      first.tabIndex = -1;
      first.focus();
    } else if (a.hash === location.hash) {
      event.preventDefault();
      showLocation();
    }
  });

  const languageToggle = $("#language-toggle");
  const languageChoices = $("#language-choices");
  const languageButtons = $$("[data-language-option]");
  function closeLanguages(refocus) {
    languageChoices.hidden = true;
    languageToggle.setAttribute("aria-expanded", "false");
    if (refocus) languageToggle.focus();
  }
  function openLanguages() {
    languageChoices.hidden = false;
    languageToggle.setAttribute("aria-expanded", "true");
    languageButtons.find(b => b.getAttribute("aria-pressed") === "true")?.focus();
  }
  function setLanguage(value, persist = true) {
    const lang = ["zh", "en", "both"].includes(value) ? value : "both";
    root.dataset.language = lang;
    root.lang = lang === "zh" ? "zh-Hans" : "en";
    $("#language-current").textContent = { en: "English", zh: "简体中文", both: "EN / 中文" }[lang];
    languageButtons.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.languageOption === lang)));
    if (persist) storage.set("language", lang);
    $("#copy-status").textContent = "";
    titleForPage();
    refreshScore();
  }
  languageToggle.addEventListener("click", () => languageChoices.hidden ? openLanguages() : closeLanguages(false));
  languageToggle.addEventListener("keydown", e => {
    if (e.key === "ArrowDown") { e.preventDefault(); openLanguages(); }
  });
  languageButtons.forEach(b => b.addEventListener("click", () => {
    setLanguage(b.dataset.languageOption);
    closeLanguages(true);
  }));
  languageChoices.addEventListener("keydown", e => {
    const i = languageButtons.indexOf(doc.activeElement);
    const jump = { ArrowDown: (i + 1) % 3, ArrowUp: (i + 2) % 3, Home: 0, End: 2 }[e.key];
    if (jump !== undefined) { e.preventDefault(); languageButtons[jump].focus(); }
  });
  doc.addEventListener("keydown", e => {
    if (e.key === "Escape" && !languageChoices.hidden) { e.preventDefault(); closeLanguages(true); }
  });
  for (const type of ["pointerdown", "focusin"]) {
    doc.addEventListener(type, e => { if (!e.target.closest(".language")) closeLanguages(false); });
  }

  const scenarios = $$(".scenario");
  const responses = new Array(scenarios.length).fill(null);
  const result = $("#quiz-result");
  function refreshScore() {
    const count = scenarios.filter((s, i) => responses[i] === Number(s.dataset.correct)).length;
    $("#quiz-score").textContent = localized(`First choices: ${count} of 3 matched the evidence.`, `首次选择中，有 ${count} / 3 项符合证据。`);
  }
  function showScenario(index, focus = true) {
    scenarios.forEach((s, i) => { s.hidden = i !== index; });
    result.hidden = index < scenarios.length;
    refreshScore();
    if (focus) {
      const destination = scenarios[index] ? $("h2", scenarios[index]) : result;
      destination.tabIndex = -1;
      destination.focus({ preventScroll: true });
      destination.scrollIntoView({ block: "nearest", behavior: "instant" });
    }
  }
  scenarios.forEach((s, index) => {
    const correct = Number(s.dataset.correct);
    const options = $$(".choice", s);
    const feedback = $(".feedback", s);
    const next = $(".quiz-next", s);
    options.forEach((option, chosen) => option.addEventListener("click", () => {
      if (responses[index] !== null) return;
      responses[index] = chosen;
      options.forEach((b, j) => {
        b.disabled = true;
        b.setAttribute("aria-disabled", "true");
        b.classList.toggle("correct", j === correct);
        b.classList.toggle("chosen", j === chosen);
      });
      const note = $(`[data-explanation="${chosen}"]`, feedback);
      note.hidden = false;
      const label = doc.createElement("p");
      label.className = "answer-key";
      const letter = String.fromCharCode(65 + correct);
      for (const [lang, text] of [["en", `Best response: ${letter}`], ["zh", `建议选择：${letter}`]]) {
        const span = doc.createElement("span");
        span.lang = lang === "zh" ? "zh-Hans" : lang;
        span.className = lang;
        span.textContent = text;
        label.append(span);
      }
      note.append(label);
      feedback.hidden = false;
      next.hidden = false;
      feedback.focus({ preventScroll: true });
      feedback.scrollIntoView({ block: "nearest", behavior: "instant" });
    }));
    next.addEventListener("click", () => showScenario(index + 1));
  });
  $("#restart-quiz").addEventListener("click", () => {
    responses.fill(null);
    for (const s of scenarios) {
      $$(".choice", s).forEach(b => { b.disabled = false; b.removeAttribute("aria-disabled"); b.classList.remove("correct", "chosen"); });
      $$(".feedback, [data-explanation], .quiz-next", s).forEach(el => { el.hidden = true; });
      $$(".answer-key", s).forEach(el => el.remove());
    }
    showScenario(0);
  });

  const boxes = $$('input[name="notice-check"]');
  const previous = storage.get("checks");
  if (previous && /^[01]{4}$/.test(previous)) boxes.forEach((b, i) => { b.checked = previous[i] === "1"; });
  function updateChecks(save = true) {
    const count = boxes.filter(b => b.checked).length;
    $("#check-count").textContent = `${count} / ${boxes.length}`;
    $("#check-meter").value = count;
    $("#check-done").hidden = count !== boxes.length;
    $("#clear-checks").disabled = count === 0;
    if (save) storage.set("checks", boxes.map(b => Number(b.checked)).join(""));
  }
  boxes.forEach(b => b.addEventListener("change", () => updateChecks()));
  $("#clear-checks").addEventListener("click", () => {
    boxes.forEach(b => { b.checked = false; });
    updateChecks();
    boxes[0].focus({ preventScroll: true });
  });
  $("#copy-plan").addEventListener("click", async () => {
    const text = $$("#plan-text p").filter(p => getComputedStyle(p).display !== "none").map(p => p.textContent).join("\n");
    let copied = false;
    try { await navigator.clipboard.writeText(text); copied = true; } catch { /* file:// and restricted browsers */ }
    if (!copied) {
      const range = doc.createRange();
      range.selectNodeContents($("#plan-text"));
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      try { copied = doc.execCommand("copy"); } catch { /* Keep the text selected. */ }
      if (copied) selection.removeAllRanges();
    }
    $("#copy-status").textContent = copied ? localized("Plan copied.", "已复制计划。") : localized("Text selected. Use your device’s Copy command.", "已选中文字，请使用设备的复制功能。");
  });

  // A real class film is a separate contribution, never implied by the example.
  const film = window.SIGNAL17_CLASS_FILM;
  if (film && typeof film.src === "string" && film.src.trim()) {
    const section = $("#class-cut");
    const player = $("video", section);
    player.src = film.src;
    for (const [lang, url] of Object.entries(film.captions || {})) {
      if (!["en", "zh"].includes(lang) || typeof url !== "string") continue;
      const track = doc.createElement("track");
      track.kind = "captions"; track.label = lang === "zh" ? "中文" : "English"; track.srclang = lang; track.src = url;
      player.append(track);
    }
    section.hidden = false;
  }
  showScenario(0, false);
  updateChecks(false);
  setLanguage(storage.get("language"), false);
  showLocation(false);
})();
