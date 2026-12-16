// The version selector in the sidebar. The site has a folder for each line of
// Stalwart releases, and a versions.json at its root naming them: this fills
// the selector from it, and moves to the same page of the version chosen, or
// to that version's first page when it has no such page. On the docs of an
// older version, it says so at the top of the page. Without a versions.json,
// as in a local build, the selector keeps the one version it was built with.
(() => {
  const box = document.getElementById("version-selector");
  if (!box) return;
  const select = box.querySelector("select");
  const current = box.dataset.line;
  const page = `${box.dataset.page}.html`;
  // This version's folder, from the page, then the folder holding every version
  const root = document.documentElement.dataset.content_root || "./";
  const site = new URL("../", new URL(root, location.href));

  const go = async (line) => {
    const there = new URL(`${line}/${page}`, site);
    try {
      const found = await fetch(there, { method: "HEAD" });
      location.assign(found.ok ? there.href + location.hash : new URL(`${line}/`, site).href);
    } catch {
      location.assign(new URL(`${line}/`, site).href);
    }
  };

  const notice = (latest) => {
    const article = document.querySelector("article[role=main]");
    if (!article || current === latest) return;
    const note = document.createElement("p");
    note.className = "version-notice";
    const link = document.createElement("a");
    link.href = new URL(`${latest}/`, site).href;
    link.textContent = `Stalwart ${latest}`;
    note.append(
      `These are the docs of jmapy-stalwart for Stalwart ${current}. The latest are for `,
      link,
      ".",
    );
    article.prepend(note);
  };

  fetch(new URL("versions.json", site))
    .then((response) => (response.ok ? response.json() : Promise.reject(response.status)))
    .then(({ latest, versions }) => {
      if (!versions.some((version) => version.line === current)) return;
      select.replaceChildren(
        ...versions.map((version) => {
          const option = document.createElement("option");
          option.value = version.line;
          option.textContent =
            `${version.line} (${version.stalwart})` + (version.line === latest ? ", latest" : "");
          option.selected = version.line === current;
          return option;
        }),
      );
      select.addEventListener("change", () => go(select.value));
      notice(latest);
    })
    .catch(() => {});
})();
