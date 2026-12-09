(function () {
  "use strict";
  const script = document.currentScript;
  if (!script) return;
  const assetRoot = new URL(".", script.src);
  const siteRoot = new URL("../", assetRoot);
  const target = document.getElementById("learning-journey");
  if (!target) return;

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  fetch(new URL("learning-journey.json", assetRoot))
    .then(function (response) {
      if (!response.ok) throw new Error("Learning path unavailable");
      return response.json();
    })
    .then(function (data) {
      if (data.schema_version !== 1 || !Array.isArray(data.modules)) throw new Error("Unsupported learning path");
      const storageKey = data.id + ":practice";
      const validIds = new Set(data.modules.map(function (m) { return m.id; }));
      let completed = new Set();
      let persistent = true;
      let track = "reader";
      try {
        const saved = JSON.parse(localStorage.getItem(storageKey) || "[]");
        if (Array.isArray(saved)) completed = new Set(saved.filter(function (id) { return validIds.has(id); }));
      } catch (_) { persistent = false; }

      target.replaceChildren();
      const controls = element("div", undefined, "journey-controls");
      const label = element("label", "Choisissez votre parcours");
      label.htmlFor = "journey-track";
      const select = element("select");
      select.id = "journey-track";
      Object.entries(data.tracks).forEach(function (entry) {
        const option = element("option", entry[1]); option.value = entry[0]; select.append(option);
      });
      controls.append(label, select);
      const summary = element("p"); summary.setAttribute("aria-live", "polite");
      const progress = element("progress"); progress.setAttribute("aria-label", "Progrès de pratique auto-déclaré");
      const next = element("p", undefined, "journey-next");
      const notice = element("p", undefined, "journey-notice"); notice.setAttribute("role", "status");
      const cards = element("div", undefined, "journey-cards");
      const exportButton = element("button", "Exporter mon relevé de pratique"); exportButton.type = "button";
      exportButton.addEventListener("click", function () {
        const record = { journey: data.id, exported_at: new Date().toISOString(), completed: Array.from(completed).sort(), claim_boundary: data.claim_boundary };
        const url = URL.createObjectURL(new Blob([JSON.stringify(record, null, 2)], {type: "application/json"}));
        const link = element("a"); link.href = url; link.download = "lng-learning-practice.json"; link.click();
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      });
      target.append(controls, summary, progress, next, notice, cards, exportButton);

      function updateSummary() {
        const visible = data.modules.filter(function (m) { return m.tracks.includes(track); });
        const count = visible.filter(function (m) { return completed.has(m.id); }).length;
        summary.textContent = count + " sur " + visible.length + " points de pratique auto-déclarés sur ce parcours.";
        progress.max = visible.length; progress.value = count;
        const recommendation = visible.find(function (m) { return !completed.has(m.id) && m.prerequisites.every(function (id) { return completed.has(id); }); });
        next.textContent = recommendation ? "Prochaine recommandée : " + recommendation.id + " — " + recommendation.title : (count === visible.length ? "Reprenez une explication sans notes, puis essayez le parcours suivant." : "Révisez les prérequis listés avant le prochain point de contrôle.");
        notice.textContent = persistent ? "Stocké uniquement dans ce navigateur. Exportez une copie avant d'effacer les données du navigateur." : "Le stockage du navigateur est indisponible. Le progrès ne dure que pour cette visite de la page ; exportez une copie avant de partir.";
      }

      function renderCards() {
        cards.replaceChildren();
        data.modules.filter(function (m) { return m.tracks.includes(track); }).forEach(function (module) {
          const card = element("article", undefined, "journey-card");
          card.append(element("p", module.phase + " · " + module.id, "journey-phase"));
          const heading = element("h3");
          const link = element("a", module.title);
          link.href = new URL(module.chapter.replace(/\.md$/, "/"), siteRoot).href;
          heading.append(link); card.append(heading, element("p", module.objective));
          card.append(element("p", "Préalable : " + (module.prerequisites.join(", ") || "Aucun"), "journey-prerequisites"));
          const details = element("details"); details.append(element("summary", "Pratique, preuves et ré-explication"));
          [["Pratique", module.practice], ["Preuves", module.evidence], ["Explication", module.explain]].forEach(function (part) {
            const paragraph = element("p"); paragraph.append(element("strong", part[0] + " : "), document.createTextNode(part[1])); details.append(paragraph);
          });
          card.append(details);
          const checkLabel = element("label", undefined, "journey-check");
          const checkbox = element("input"); checkbox.type = "checkbox"; checkbox.checked = completed.has(module.id);
          checkbox.addEventListener("change", function () {
            if (checkbox.checked) completed.add(module.id); else completed.delete(module.id);
            try { localStorage.setItem(storageKey, JSON.stringify(Array.from(completed).sort())); } catch (_) { persistent = false; }
            updateSummary();
          });
          checkLabel.append(checkbox, document.createTextNode(module.checkpoint)); card.append(checkLabel); cards.append(card);
        });
        updateSummary();
      }
      select.addEventListener("change", function () { track = select.value; renderCards(); });
      renderCards();
    })
    .catch(function () { target.replaceChildren(element("p", "Le parcours interactif n'a pas pu se charger. Les dix chapitres et la méthode d'étude restent disponibles ci-dessous.")); });
})();
