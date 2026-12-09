(function (root) {
  'use strict';
  const KEY = 'lng-first-session-v1:notes';
  function number(value, scale = 1, places = 2) {
    return typeof value === 'number' && Number.isFinite(value) ? (value * scale).toFixed(places) : 'indisponible';
  }
  function flag(value) { return value === true ? 'DISPONIBLE' : value === false ? 'INDISPONIBLE' : 'INCONNU'; }
  function cleanProgress(value, count) {
    if (!value || typeof value !== 'object') return {step: 0, notes: {}};
    const step = Number.isInteger(value.step) && value.step >= 0 && value.step < count ? value.step : 0;
    const notes = {};
    if (value.notes && typeof value.notes === 'object') {
      for (let i = 0; i < count; i++) if (typeof value.notes[i] === 'string') notes[i] = value.notes[i].slice(0, 8000);
    }
    return {step, notes};
  }
  function telemetry(snapshot) {
    const cargo = snapshot?.cargo?.ready === true ? snapshot.cargo : {};
    const pms = snapshot?.pms?.ready === true ? snapshot.pms : {};
    const vessel = snapshot?.vessel?.ready === true ? snapshot.vessel.links || {} : {};
    return [
      ['Alimentation du bus', flag(vessel.busAvailable)], ['Puissance cargo', flag(vessel.cargoPowerAvailable)],
      ['Fréquence du bus (Hz)', number(pms.frequencyHz)], ['Réserve tournante (kW)', number(pms.spinningReserveKW, 1, 0)],
      ['Commande de pompe', typeof cargo.pumpCmd === 'boolean' ? String(cargo.pumpCmd) : 'inconnu'],
      ['Retour de pompe', typeof cargo.pumpFeedback === 'boolean' ? String(cargo.pumpFeedback) : 'inconnu'],
      ['Niveau source (m)', number(cargo.levelSource)], ['Niveau destination (m)', number(cargo.levelDestination)],
      ['Débit réel du modèle (m³/s)', number(cargo.flow)], ['Débit mesuré du modèle (m³/s)', number(cargo.flowMeasured)],
      ['Débit converti (m³/h)', number(cargo.flowMeasured, 3600, 0)]
    ];
  }
  const api = {number, flag, cleanProgress, telemetry};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (!root.document) return;
  const doc = root.document;
  const target = doc.getElementById('guided-session');
  if (!target) return;
  function el(tag, text, cls) {
    const n = doc.createElement(tag); if (text !== undefined) n.textContent = text;
    if (cls) n.className = cls; return n;
  }
  async function start() {
    try {
      const response = await fetch('/static/first-session.json');
      if (!response.ok) throw new Error('Lesson unavailable');
      const course = await response.json();
      if (course.id !== 'lng-first-session-v1' || !Array.isArray(course.steps) || course.steps.length !== 7) throw new Error('Invalid lesson');
      let saved = null, persistent = true;
      try { saved = JSON.parse(localStorage.getItem(KEY)); } catch (_) { persistent = false; }
      let state = cleanProgress(saved, course.steps.length);
      function save() {
        try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (_) { persistent = false; }
        storage.textContent = persistent ? 'Les notes de pratique privées restent dans ce navigateur. Elles ne constituent pas une preuve vérifiée. Exportez-les avant d’effacer les données du navigateur.' : 'Stockage du navigateur indisponible : les notes ne durent que pour cette visite. Exportez-les pour les conserver.';
      }
      const title = el('h1', course.title);
      const summary = el('p', course.outcome, 'guided-lead');
      const boundary = el('p', `${course.evidence_boundary} ${course.claim_boundary}`, 'guided-evidence-boundary');
      const nav = el('nav', undefined, 'guided-steps'); nav.setAttribute('aria-label', 'Étapes de la première session');
      const article = el('article', undefined, 'guided-card');
      const heading = el('h2'); heading.tabIndex = -1;
      const why = el('p'); const figure = el('img'); figure.src = '/static/diagrams/first-session.svg';
      figure.alt = 'Le liquide passe du réservoir du navire à terre via une pompe et un clapet. Le PMS alimente la pompe. Les commandes et les retours traversent Modbus ; la publication PLC via OPC UA vers l’HMI et l’historique est un chemin mis en service séparément.';
      figure.className = 'guided-diagram';
      const layer = el('p', undefined, 'guided-layer');
      const action = el('p'); const command = el('pre', undefined, 'code');
      const expect = el('p'); const trouble = el('details'); trouble.append(el('summary', 'Si le résultat est différent')); const troubleText = el('p'); trouble.append(troubleText);
      const packet = el('div', undefined, 'guided-packet');
      packet.append(el('h3', 'Réponse illustrée — pas votre capture en direct'), el('pre', '00 01 | 00 00 | 00 05 | 01 | 04 | 02 | 07 08', 'code'), el('p', 'Transaction 1 · protocole 0 · longueur 5 · unité 1 · fonction 04 · 2 octets de données · valeur 1800. L’adresse demandée figure dans la demande, elle n’est pas répétée dans cette réponse.'));
      const live = el('section', undefined, 'guided-live'); live.append(el('h3', 'Observation du modèle en direct — distincte de l’illustration'));
      const freshness = el('p', 'En attente des données du modèle en direct. Les leçons restent disponibles.'); freshness.setAttribute('role', 'status');
      const values = el('dl', undefined, 'guided-values'); live.append(freshness, values);
      const question = el('label'); question.htmlFor = 'guided-notes';
      const notes = el('textarea'); notes.id = 'guided-notes'; notes.rows = 4; notes.maxLength = 8000;
      notes.placeholder = 'Votre explication, vos observations et vos incertitudes. N’entrez pas d’identifiants.';
      const reference = el('a', 'Lire la leçon détaillée sur GitHub');
      const controls = el('div', undefined, 'guided-controls');
      const previous = el('button', 'Précédent'); const next = el('button', 'Étape suivante');
      previous.type = next.type = 'button'; controls.append(previous, next);
      const storage = el('p', undefined, 'note');
      const exportButton = el('button', 'Exporter les notes de pratique'); exportButton.type = 'button';
      exportButton.addEventListener('click', () => {
        const data = {journey: course.id, exported_at: new Date().toISOString(), ...state, boundary: 'Pratique auto-déclarée, pas une preuve d’acceptation d’exécution'};
        const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], {type: 'application/json'}));
        const a = el('a'); a.href = url; a.download = 'lng-first-session-notes.json'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
      });
      article.append(heading, why, figure, layer, el('h3', 'À faire'), action, command, el('h3', 'Observation attendue'), expect, packet, trouble, live, el('h3', 'Expliquez-le avec vos propres mots'), question, notes, reference, controls);
      target.replaceChildren(title, summary, boundary, nav, article, storage, exportButton);
      const buttons = course.steps.map((step, i) => {
        const b = el('button', `${i + 1}. ${step.title}`); b.type = 'button';
        b.addEventListener('click', () => move(i)); nav.append(b); return b;
      });
      function render(focus) {
        const step = course.steps[state.step];
        heading.textContent = `Étape ${state.step + 1} sur ${course.steps.length} — ${step.title}`;
        why.textContent = step.why; layer.textContent = `Repère dans le diagramme : ${step.layer}. Les flèches décrivent des relations, pas du trafic capturé.`;
        action.textContent = step.action; command.textContent = step.command; command.hidden = !step.command;
        expect.textContent = step.expect; troubleText.textContent = step.trouble; trouble.open = false;
        packet.hidden = step.id !== 'packet'; question.textContent = step.explain; notes.value = state.notes[state.step] || '';
        reference.href = 'https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab/blob/main/' + step.reference;
        previous.disabled = state.step === 0; next.disabled = state.step === course.steps.length - 1;
        next.textContent = next.disabled ? 'Chemin de la première session terminé — relisez votre explication' : 'Étape suivante';
        buttons.forEach((b, i) => { b.setAttribute('aria-current', i === state.step ? 'step' : 'false'); });
        save(); if (focus) heading.focus();
      }
      function move(i) { state.step = Math.max(0, Math.min(course.steps.length - 1, i)); render(true); }
      notes.addEventListener('input', () => { state.notes[state.step] = notes.value; save(); });
      previous.addEventListener('click', () => move(state.step - 1)); next.addEventListener('click', () => move(state.step + 1));
      render(false);
      async function poll() {
        try {
          const controller = new AbortController(); const timeout = setTimeout(() => controller.abort(), 10000);
          let response;
          try { response = await fetch('/api/snapshot', {signal: controller.signal}); } finally { clearTimeout(timeout); }
          if (!response.ok) throw new Error('Snapshot unavailable');
          const snapshot = await response.json();
          values.replaceChildren(); telemetry(snapshot).forEach(([label, value]) => { values.append(el('dt', label), el('dd', value)); });
          freshness.textContent = snapshot?.cargo?.ready === true ? `Réponse du modèle reçue à ${new Date().toLocaleTimeString()}. Ceci n’est pas un contrôle de fraîcheur PLC, PCAP ou historien.` : 'Modèle cargo indisponible ou pas prêt. Les valeurs inconnues ne sont pas zéro ; la leçon reste lisible.';
        } catch (_) {
          values.replaceChildren();
          freshness.textContent = 'Observation en direct indisponible. Relevés précédents effacés ; aucun échantillon simulé n’a été substitué. Vous pouvez poursuivre la lecture.';
        }
        setTimeout(poll, 2500); // No overlapping requests, even with slow upstreams.
      }
      poll();
    } catch (_) {
      target.replaceChildren(el('p', 'La leçon guidée n’a pas pu se charger. Lisez la première investigation Cargo via le lien GitHub ci-dessous. Aucune preuve en direct ni progression n’a été déduite.'));
    }
  }
  start();
})(typeof window === 'undefined' ? {} : window);
