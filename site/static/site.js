const html = document.documentElement;

function saveLanguage(lang) {
  try {
    localStorage.setItem("skydive.language", lang);
  } catch { /* Browsing without storage still works. */ }
}

const find = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const localized = (en, zh) => html.lang === "zh-CN" ? zh : en;
const normalize = value => value.normalize("NFKC").trim().toLowerCase().replace(/\s+/g, " ");

function setupFilter(input) {
  const sectionButtons = all("[data-section-filter]");
  const sections = all(".skill-section").map(element => ({
    element,
    id: element.dataset.section,
    countNode: element.querySelector(".section-count")
  }));
  // Search both translations together while displaying the active language.
  const topics = all(".topic").map(element => ({
    element,
    section: element.closest(".skill-section")?.dataset.section || "",
    text: normalize([...element.children].map(row =>
      row.textContent + " " + row.dataset.tags
    ).join(" "))
  }));
  let activeSection = "";

  function update() {
    const query = normalize(input.value);
    const countsBySection = new Map();
    let totalMatchingAll = 0;
    let visibleCount = 0;

    for (const { element, section, text } of topics) {
      const matchesQuery = !query || text.includes(query);
      if (matchesQuery) {
        totalMatchingAll++;
        if (section) countsBySection.set(section, (countsBySection.get(section) || 0) + 1);
      }
      const matchesSection = !activeSection || section === activeSection;
      element.hidden = !(matchesQuery && matchesSection);
      if (!element.hidden) visibleCount++;
    }

    for (const { element, id, countNode } of sections) {
      const sectionMatches = countsBySection.get(id) || 0;
      element.hidden = Boolean(activeSection && activeSection !== id) || sectionMatches === 0;
      if (countNode) countNode.textContent = sectionMatches;
    }

    for (const button of sectionButtons) {
      const target = button.dataset.sectionFilter;
      const countNode = button.querySelector(".count");
      if (countNode) {
        countNode.textContent = target ? (countsBySection.get(target) || 0) : totalMatchingAll;
      }
    }

    find(".total").textContent = visibleCount;
    find('.metadata [data-lang="en"]').textContent = visibleCount === 1 ? "skill" : "skills";
    find(".empty").hidden = visibleCount > 0;
  }

  sectionButtons.forEach(button => button.onclick = () => {
    activeSection = button.dataset.sectionFilter;
    sectionButtons.forEach(item => item.setAttribute("aria-pressed", item === button));
    update();
  });
  return update;
}

const indexes = new Map();
function loadIndex(lang) {
  if (!indexes.has(lang)) {
    const request = fetch(`./api/search-${lang}.json`)
      .then(response => {
        if (!response.ok) throw new Error(response.status);
        return response.json();
      })
      .then(records => records.map(skill => {
        const slug = skill.webPath.split("/").at(-2);
        return {
          skill,
          key: skill.app + "/" + slug,
          text: normalize([skill.title, skill.description, slug, ...skill.tags].join(" "))
        };
      }))
      .catch(() => {
        indexes.delete(lang); // Retry on the next search.
        return null;
      });
    indexes.set(lang, request);
  }
  return indexes.get(lang);
}

function resultCard(skill, icon) {
  const link = document.createElement("a");
  link.className = "row";
  link.href = "./" + skill.webPath;
  const image = icon.cloneNode();
  image.width = image.height = 28;
  const content = document.createElement("div");
  content.className = "row-content";
  const title = document.createElement("h3");
  title.textContent = skill.title;
  const description = document.createElement("p");
  description.textContent = skill.appName + " · " + skill.description;
  content.append(title, description);
  link.append(image, content);
  return link;
}

function setupHome(input) {
  const grid = find(".apps");
  const apps = all(".app");
  const icons = new Map(apps.map(app => [app.dataset.app, app.querySelector("img")]));
  const filters = all("[data-filter]");
  const matches = find("#matches");
  const results = find(".skills");
  let category = "";
  let revision = 0;

  async function update() {
    const current = ++revision;
    const query = normalize(input.value);
    const matchingApps = new Set();
    for (const app of apps) {
      const matchesCategory = !category || category === app.dataset.category;
      app.hidden = !matchesCategory || !normalize(app.dataset.names).includes(query);
      if (!app.hidden) matchingApps.add(app.dataset.app);
    }
    grid.hidden = !matchingApps.size;
    matches.hidden = !query;
    results.replaceChildren();
    if (!query) return;

    find(".empty").hidden = find(".error").hidden = true;
    find(".total").textContent = "…";
    // A query in the other script can still find the active translation.
    const crossLanguage = localized(/\p{Script=Han}/u, /[a-z]/).test(query);
    const [index, translations] = await Promise.all([
      loadIndex(html.lang),
      crossLanguage ? loadIndex(localized("zh-CN", "en")) : null
    ]);
    if (current !== revision) return; // Query, category or language changed during fetch.
    if (!index) {
      find(".error").hidden = false;
      find(".total").textContent = "";
      return;
    }
    const translated = new Set();
    for (const { key, text } of translations || []) {
      if (text.includes(query)) translated.add(key);
    }
    const cards = document.createDocumentFragment();
    for (const { skill, key, text } of index) {
      if (category && skill.category !== category) continue;
      if (matchingApps.has(skill.app) || text.includes(query) || translated.has(key)) {
        cards.append(resultCard(skill, icons.get(skill.app)));
      }
    }
    find(".total").textContent = cards.childElementCount;
    find(".empty").hidden = !!cards.childElementCount;
    results.append(cards);
  }

  input.addEventListener("focus", () => loadIndex(html.lang));
  filters.forEach(button => button.onclick = () => {
    category = button.dataset.filter;
    filters.forEach(item => item.setAttribute("aria-pressed", item === button));
    update();
  });
  return update;
}

function setupSearch(input) {
  const update = find(".apps") ? setupHome(input) : setupFilter(input);
  find("button.language").onclick = () => {
    html.lang = localized("zh-CN", "en");
    saveLanguage(html.lang);
    update();
  };
  document.addEventListener("keydown", event => {
    if (event.key === "/" && !event.metaKey && !event.ctrlKey && !event.altKey &&
        !event.target.matches("input, textarea, [contenteditable]")) {
      event.preventDefault();
      input.focus();
    }
  });
  input.addEventListener("input", update);
  // The browser may restore the search text when navigating back from a reader.
  window.addEventListener("pageshow", event => {
    if (event.persisted) html.lang = preferredLanguage();
    update();
  });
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

if (find(".searchbox")) setupSearch(find(".searchbox input"));
if (find("dialog")) setupZoom(find("dialog"));
find("footer details").addEventListener("toggle", event => {
  if (event.target.open) event.target.scrollIntoView({ block: "nearest" });
});
all("a.language").forEach(link => link.onclick = () => saveLanguage(link.hreflang));
all("[data-copy]").forEach(button => button.onclick = () => copy(button));
