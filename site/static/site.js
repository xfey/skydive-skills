const html = document.documentElement;
const isReader = html.hasAttribute("data-reader");

function setLanguage(lang) {
  html.lang = lang;
  try {
    localStorage.setItem("skydive.language", lang);
  } catch { /* Browsing without storage still works. */ }
}

// Apply the preference before first paint. A reader's URL always wins.
let preferred = navigator.language.startsWith("zh") ? "zh-CN" : "en";
try {
  preferred = localStorage.getItem("skydive.language") || preferred;
} catch {}
setLanguage(isReader ? html.lang : preferred === "zh-CN" ? "zh-CN" : "en");

const find = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const localized = (en, zh) => html.lang === "zh-CN" ? zh : en;
const normalize = value => value.normalize("NFKC").trim().toLowerCase().replace(/\s+/g, " ");

function setupSearch(input) {
  const grid = find(".apps");
  const apps = all(".app");
  const features = all(".feature");
  const filters = all("[data-filter]");
  // Index translations together, then show only the active language.
  const topics = all(".topic").map(element => ({
    element,
    text: normalize([...element.children].map(row =>
      row.textContent + " " + row.dataset.tags
    ).join(" "))
  }));
  let category = "";
  const inCategory = element => !category || element.dataset.category === category;

  function update() {
    const query = normalize(input.value);
    const matchingApps = new Set();
    apps.forEach(app => {
      const matches = inCategory(app) && normalize(app.dataset.names).includes(query);
      app.hidden = !matches;
      if (matches) matchingApps.add(app.dataset.app);
    });
    let count = 0;
    for (const { element, text } of topics) {
      element.hidden = !inCategory(element) ||
        !(matchingApps.has(element.dataset.app) || text.includes(query));
      if (!element.hidden) count++;
    }
    find(".total").textContent = count;
    find(".empty").hidden = count > 0;
    if (grid) {
      grid.hidden = !matchingApps.size;
      find("#browse").hidden = !!query;
      find("#results").hidden = !query;
      find("#matches").hidden = !query;
      features.forEach(card => card.hidden = !inCategory(card));
      if (features.length) find("#featured").hidden = !!query || features.every(card => card.hidden);
    }
  }

  function localizeInput() {
    input.placeholder = localized(input.dataset.en, input.dataset.zh);
    input.setAttribute("aria-label", input.placeholder);
  }

  find("button.language").onclick = () => {
    setLanguage(localized("zh-CN", "en"));
    localizeInput();
    update();
  };
  filters.forEach(button => button.onclick = () => {
    category = button.dataset.filter;
    filters.forEach(item => item.setAttribute("aria-pressed", item === button));
    update();
  });
  document.addEventListener("keydown", event => {
    if (event.key === "/" && !event.metaKey && !event.ctrlKey && !event.altKey &&
        !event.target.matches("input, textarea, [contenteditable]")) {
      event.preventDefault();
      input.focus();
    }
  });
  input.addEventListener("input", update);
  // The browser may restore the search text when navigating back from a reader.
  window.addEventListener("pageshow", () => {
    try {
      html.lang = localStorage.getItem("skydive.language") || html.lang;
    } catch {}
    localizeInput();
    update();
  });
  localizeInput();
  update();
}

function setupZoom(dialog) {
  const preview = dialog.querySelector("img");
  all(".zoom").forEach(link => link.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    preview.src = link.href;
    preview.alt = link.querySelector("img").alt;
    dialog.showModal();
    const frame = preview.parentElement;
    frame.scrollLeft = (frame.scrollWidth - frame.clientWidth) / 2;
  });
  dialog.onclick = () => dialog.close();
}

let toastTimer;
async function copy(button) {
  const toast = find(".toast");
  try {
    let text;
    if (button.dataset.copy === "markdown") {
      const response = await fetch("SKILL.md");
      if (!response.ok) throw new Error(response.status);
      text = await response.text();
    } else {
      text = find("#instructions").innerText;
    }
    await navigator.clipboard.writeText(text);
    toast.textContent = localized("Copied", "已复制");
  } catch {
    toast.textContent = localized("Couldn’t copy. Check clipboard access.", "无法复制，请检查剪贴板权限。");
  }
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.textContent = "", 2400);
}

document.addEventListener("DOMContentLoaded", () => {
  if (find(".searchbox")) setupSearch(find(".searchbox input"));
  if (find("dialog")) setupZoom(find("dialog"));
  all("[data-copy]").forEach(button => button.onclick = () => copy(button));
});
