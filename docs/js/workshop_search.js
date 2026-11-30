const queryInput = document.querySelector("#workshop-query");
const results = document.querySelector("#workshop-results");
const pageIndex = document.querySelector("#workshop-index");

const normalize = (value) => value.toLowerCase().normalize("NFD")
  .replace(/\p{Diacritic}/gu, "").replace(/đ/g, "d");

if (queryInput && results && pageIndex) {
  const pages = [...pageIndex.content.querySelectorAll("a")].map((link) => ({
    link,
    terms: normalize(link.textContent + " " + link.dataset.terms),
  }));

  function showMatches() {
    const query = normalize(queryInput.value.trim());
    results.replaceChildren();
    results.hidden = query.length < 2;
    if (results.hidden) return;

    const words = query.split(/\s+/);
    const matches = pages.filter((page) => words.every((word) => page.terms.includes(word)));
    for (const match of matches.slice(0, 8)) {
      results.append(match.link.cloneNode(true));
    }
    if (!matches.length) {
      const message = document.createElement("span");
      message.textContent = results.dataset.empty;
      results.append(message);
    }
  }

  queryInput.addEventListener("input", showMatches);
  queryInput.addEventListener("focus", showMatches);
  queryInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !results.hidden) results.querySelector("a")?.click();
    if (event.key === "Escape") results.hidden = true;
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".workshop-search")) results.hidden = true;
  });
}

// Older published pages have a single shortcut. Update it to match new Hugo pages.
const shortcuts = document.querySelector("#shortcuts");
const shortcutList = shortcuts?.querySelector("ul");
if (shortcutList?.children.length === 1) {
  const links = [
    ["aws", "AWS Study Group - Blog", "https://awsstudygroup.com/"],
    ["facebook", "AWS Study Group - FB Group", "https://www.facebook.com/groups/awsstudygroupfcj"],
    ["github", "My GitHub", "https://github.com/Tran-Tuyen-144"],
  ];
  const rows = links.map(([brand, label, url]) => {
    const row = document.createElement("li");
    const link = document.createElement("a");
    const icon = document.createElement("i");
    icon.className = "fab fa-" + brand + " fa-fw";
    icon.setAttribute("aria-hidden", "true");
    link.className = "padding";
    link.href = url;
    link.append(icon, " " + label);
    row.append(link);
    return row;
  });
  shortcuts.querySelector("h3").textContent = "More";
  shortcutList.replaceChildren(...rows);
}
