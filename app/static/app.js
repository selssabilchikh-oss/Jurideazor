/* Jurideazor — interface (sans build). Toutes les données viennent de l'API (app/api.py). */
const $ = (sel) => document.querySelector(sel);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const frDate = (iso) => (iso ? iso.split('-').reverse().join('/') : '—');
const state = { langue: 'fr' };
const NOMS = { loi: 'Loi', ord: 'Ord.', dl: 'Décret législatif', de: 'Décret exécutif', lf: 'Loi de finances', const: 'Constitution' };
const joli = (id) => String(id ?? '').replace(/^([a-z]+):([^/]+)(?:\/art:(.+))?$/, (m, t, n, a) => `${NOMS[t] || t} ${n}${a ? `, art. ${a}` : ''}`);
/* Rendu Markdown minimal si les bibliothèques (CDN) ne sont pas chargées. */
function miniMarkdown(md) {
  const inline = (t) => esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>');
  return md.split(/\n{2,}/).map((bloc) => {
    const lignes = bloc.split('\n');
    if (lignes.every((l) => /^\s*[-*] /.test(l))) return `<ul>${lignes.map((l) => `<li>${inline(l.replace(/^\s*[-*] /, ''))}</li>`).join('')}</ul>`;
    if (lignes.length > 1 && lignes.every((l) => l.trim().startsWith('|'))) {
      const rows = lignes.filter((l) => !/^\s*\|[\s:|-]+\|\s*$/.test(l)).map((l) => l.trim().replace(/^\||\|$/g, '').split('|'));
      return `<table>${rows.map((r, i) => `<tr>${r.map((c) => i ? `<td>${inline(c.trim())}</td>` : `<th>${inline(c.trim())}</th>`).join('')}</tr>`).join('')}</table>`;
    }
    return `<p>${lignes.map(inline).join('<br>')}</p>`;
  }).join('');
}

const EXEMPLES = [
  { id: 'KARIM', tag: 'Art. 12', texte: 'Cas de Karim : CDD de 1995 sur un poste permanent, rompu sans préavis en 1998' },
  { id: 'Q21', tag: 'Art. 12', texte: 'En mars 1995, dans quels cas pouvait-on conclure un CDD ?' },
  { id: 'Q25', tag: 'Art. 22', texte: 'Durée légale du travail en 1996 (question en arabe)' },
  { id: 'Q28', tag: 'Art. 87 bis', texte: 'En juin 2016, l’article 87 bis s’applique-t-il encore ?' },
  { id: 'CQ7', tag: 'Art. 87 bis', texte: 'L’article 87 bis est-il en vigueur ? Quel texte l’a abrogé ?' },
  { id: 'CQ9', tag: 'Const.', texte: 'Quels articles de la Constitution parlent du droit de grève ?' },
];

/* ---------------------------------------------------------------- utilitaires */
async function api(path, options) {
  const r = await fetch(path, options);
  const body = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(body.detail || `Erreur ${r.status}`);
  return body;
}
function store(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* stockage indisponible */ } }
function load(key, fallback) { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch (e) { return fallback; } }
function params() { return new URLSearchParams(location.hash.split('?')[1] || ''); }
function setCrumb(t) { $('#crumb').textContent = t; }
function markActive(route) {
  document.querySelectorAll('.nav-item[data-route]').forEach((a) => a.classList.toggle('active', a.dataset.route === route));
}
function addRecent(label, href) {
  const list = load('recents', []).filter((r) => r.href !== href);
  list.unshift({ label, href });
  store('recents', list.slice(0, 6));
  renderRecents();
}
function renderRecents() {
  const list = load('recents', []);
  $('#recents').innerHTML = list.length
    ? list.map((r) => `<a href="${esc(r.href)}" title="${esc(r.label)}">${esc(r.label)}</a>`).join('')
    : '<span class="muted-dark">Aucune recherche</span>';
}

/* ---------------------------------------------------------------- accueil */
function viewAccueil() {
  setCrumb('Nouvelle recherche'); markActive('');
  $('#view').innerHTML = `
  <div class="wrap">
    <div class="eyebrow">Assistant juridique · loi 90-11</div>
    <h1 class="hero-title">Comprendre la loi.<br>Se fier à la source.</h1>
    <p class="hero-sub">Chaque réponse cite l'article et la version en vigueur à la date de vos faits.</p>
    <form class="card ask" id="ask">
      <label class="label" for="q">Votre question</label>
      <textarea id="q" placeholder="Ex. : mon employeur peut-il rompre mon CDD sans préavis ?"></textarea>
      <div class="ask-bar">
        <label for="d">Date des faits</label><input id="d" type="date" min="1990-01-01">
        <span class="hint">facultative : sans date, la version actuelle</span>
        <span class="spacer"></span>
        <button class="btn-dark" type="submit">Interroger le corpus →</button>
      </div>
    </form>
    <div class="chips"><span class="hint">Exemples :</span>
      ${EXEMPLES.map((e) => `<a class="chip" href="#/reponse?id=${e.id}"><span class="tag">${esc(e.tag)}</span>${esc(e.texte)}</a>`).join('')}
    </div>
    <p class="foot">Textes issus du Journal officiel (JORADP). Jurideazor informe ; il ne remplace pas un avocat.
    Hors périmètre, il répond « je ne trouve pas de règle dans le corpus ».</p>
  </div>`;
  $('#ask').addEventListener('submit', (ev) => {
    ev.preventDefault();
    const q = $('#q').value.trim();
    if (!q) return;
    const d = $('#d').value;
    location.hash = `#/reponse?q=${encodeURIComponent(q)}${d ? `&date=${d}` : ''}`;
  });
}

/* ---------------------------------------------------------------- réponse */
async function viewReponse() {
  markActive(''); setCrumb('Réponse');
  const p = params();
  const id = p.get('id'), q = p.get('q'), date = p.get('date');
  const exemple = EXEMPLES.find((e) => e.id === id);
  $('#view').innerHTML = `<div class="wrap"><p><span class="spinner"></span>Recherche des articles et rédaction de la réponse…</p></div>`;
  let r;
  try {
    r = await api('/api/repondre', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(id ? { question_id: id } : { question: q, date, langue: state.langue }),
    });
  } catch (e) {
    $('#view').innerHTML = `<div class="wrap"><div class="error">${esc(e.message)}</div><p><a href="#/">← Revenir aux exemples</a></p></div>`;
    return;
  }
  const titre = String(exemple?.texte || r.question || q || id || 'Réponse');
  setCrumb(titre.length > 60 ? titre.slice(0, 60) + '…' : titre);
  addRecent(titre, location.hash);

  const ar = r.langue === 'ar';
  const markdown = r.reponse ?? [
    `**a) Réponse courte**\n\n${r.reponse_courte ?? ''}`, `**b) Explication simple**\n\n${r.explication ?? ''}`,
    `**d) Niveau de confiance et limites**\n\n${r.confiance ?? ''}\n\n${(r.limites || []).map((l) => `- ${l}`).join('\n')}`,
  ].join('\n\n');
  let rendu;
  try { rendu = window.marked && window.DOMPurify ? DOMPurify.sanitize(marked.parse(String(markdown))) : miniMarkdown(String(markdown)); }
  catch (e) { console.error(e); rendu = `<pre style="white-space:pre-wrap">${esc(markdown)}</pre>`; }
  const html = rendu
    .replace(/<table>/g, '<div class="table-wrap"><table>').replace(/<\/table>/g, '</table></div>');
  let comparaisonLLM = '';
  if (id) {
    try {
      const qualite = await api('/api/qualite');
      const comparaison = qualite.comparaison_brute || {};
      const item = (comparaison.questions || []).find((q) => q.id === id);

      if (item) {
        let contenuLLM = '';
        if (!item.llm_applicable) {
          contenuLLM = `<p class="hint">${esc(item.llm_seul?.raison || 'Comparaison non applicable.')}</p>`;
        } else if (item.llm_seul?.statut === 'ok' && typeof item.llm_seul.answer === 'string') {
          const texteLLM = item.llm_seul.answer;
          let renduLLM;
          try {
            renduLLM = window.marked && window.DOMPurify
              ? DOMPurify.sanitize(marked.parse(texteLLM))
              : miniMarkdown(texteLLM);
          } catch (e) {
            renduLLM = `<pre style="white-space:pre-wrap">${esc(texteLLM)}</pre>`;
          }
          contenuLLM = renduLLM
            .replace(/<table>/g, '<div class="table-wrap"><table>')
            .replace(/<\/table>/g, '</table></div>');
        } else {
          contenuLLM = `<p class="hint">Réponse indisponible (statut : ${esc(item.llm_seul?.statut || 'inconnu')}).</p>`;
        }

        comparaisonLLM = `
          <section class="q-section" style="margin-top:18px">
            <h2>Réponse du LLM seul (sans documents)</h2>
            <p class="meta">Même question · Modèle : ${esc(comparaison.model || '?')} · Résultat enregistré, sans nouvel appel.</p>
            <div ${ar ? 'dir="rtl"' : ''}>${contenuLLM}</div>
          </section>`;
      }
    } catch (e) {
      console.warn('Comparaison LLM seul indisponible :', e);
    }
  }

  const citations = (r.citations || []).filter((c) => c && c.article);
  const trace = (r.trace || []).filter(Boolean);

  $('#view').innerHTML = `
  <div class="answer-layout">
    <section class="answer-main">
      <div class="bubble" ${ar ? 'dir="rtl"' : ''}>${esc(r.question || q)}</div>
      <div class="steps">
        ${trace.slice(0, 6).map(etape).join('')}
        <button class="pill" id="btn-trace" type="button" style="margin-left:auto">Voir la trace</button>
      </div>
      <pre class="trace" id="trace" hidden>${esc(trace.map((t) => `${t.ok ? '✓' : '⚠'} ${t.texte}${t.detail ? ' — ' + t.detail : ''}`).join('\n'))}\n\nAppels au LLM : ${esc(r.appels_llm)} · cache : ${r.cache ? 'oui' : 'non'}</pre>
      <article class="fiche" ${ar ? 'dir="rtl"' : ''}><h1>${ar ? 'بطاقة الجواب' : 'Fiche de réponse'}</h1>${html}</article>
      ${comparaisonLLM}
      <p class="meta" ${ar ? 'dir="rtl"' : ''}>${ar ? 'النظام يُعلم ولا يعوّض المحامي.' : 'Le système informe ; il ne remplace pas un avocat.'}</p>
    </section>
    <aside class="answer-side">
      <div class="label">c · Articles cités (${citations.length})</div>
      ${citations.length ? `<div class="tabs">${citations.map((c, i) => `<button class="tab" data-i="${i}" type="button">[${i + 1}] Art. ${esc(c.article.split('/art:')[1])}</button>`).join('')}</div><div id="source"></div>`
        : '<p class="hint">Aucun article de la loi 90-11 cité dans la chaîne.</p>'}
    </aside>
  </div>`;

  $('#btn-trace').addEventListener('click', () => {
    const t = $('#trace'); t.hidden = !t.hidden;
    $('#btn-trace').textContent = t.hidden ? 'Voir la trace' : 'Masquer la trace';
  });
  document.querySelectorAll('.tab').forEach((b) => b.addEventListener('click', () => showSource(citations, +b.dataset.i, r.langue)));
  if (citations.length) showSource(citations, 0, r.langue);
}

/* Une étape de la trace devient une pastille : ✓ preuve trouvée, ⚠ manque ou limite. */
function etape(t) {
  const texte = String(t?.texte ?? '');
  const label = texte.length > 44 ? texte.slice(0, 44) + '…' : texte;
  return `<span class="step ${t.ok ? '' : 'warn'}" title="${esc(texte + (t.detail ? ' — ' + t.detail : ''))}">${t.ok ? '✓' : '⚠'} ${esc(label)}</span>`;
}

const cacheArticles = {};
async function showSource(citations, i, langue) {
  document.querySelectorAll('.tab').forEach((b) => b.classList.toggle('on', +b.dataset.i === i));
  const c = citations[i];
  $('#source').innerHTML = '<p class="hint"><span class="spinner"></span>Lecture de l’article…</p>';
  try {
    const url = `/api/article/${encodeURIComponent(c.article)}?langue=${langue === 'ar' ? 'ar' : 'fr'}${c.date ? `&date=${c.date}` : ''}`;
    const a = cacheArticles[url] ??= await api(url);
    $('#source').innerHTML = sourceCard(a);
  } catch (e) {
    $('#source').innerHTML = `<div class="error">${esc(e.message)}</div>`;
  }
}

function sourceCard(a) {
  const v = a.version || {};
  const datee = v.statut === 'version_disponible';
  const badge = a.abrogation?.abroge ? '<span class="badge bad">⛔ abrogé</span>'
    : datee ? '<span class="badge ok">version datée</span>' : '<span class="badge warn">⚠ non datée</span>';
  const meta = datee
    ? `Version au ${frDate(a.date)} : du ${frDate(v.date_debut)} au ${v.date_fin ? frDate(v.date_fin) : 'aujourd’hui'} · ${esc(joli(v.texte_source))} · ${esc(v.jo)}${v.page ? `, p. ${esc(v.page)}` : ''}`
    : `Édition ${esc(v.edition || '?')}${v.relu ? ', relue' : ''} · pas de dates de validité dans le corpus`;
  return `
  <div class="source">
    <div class="source-head"><span>Article ${esc(a.numero).replace(/-/g, '\u2011')} · ${esc(joli(a.texte)).replace(/-/g, '\u2011')}</span>${badge}</div>
    <div class="source-body">
      <div class="meta">${meta}</div>
      ${a.abrogation?.abroge ? `<div class="alert bad">Abrogé avec effet au ${frDate(a.abrogation.date_abrogation)} par ${esc(joli(a.abrogation.source_abrogation))}${a.abrogation.origine_date ? ` (${esc(a.abrogation.origine_date)})` : ''}. Ne pas l’appliquer comme règle actuelle.</div>` : ''}
      ${a.divergence_ar_fr ? `<div class="alert info">🔀 Écart constaté entre l’édition arabe et l’édition française : ${esc(a.divergence_ar_fr)}</div>` : ''}
      <div class="label">${a.abrogation?.abroge ? `Texte historique (édition ${esc(v.edition || '?')}) · non applicable au ${frDate(a.date)}`
        : datee ? `Texte applicable au ${frDate(a.date)}` : `Texte de l’édition ${esc(v.edition || '?')} · version applicable au ${frDate(a.date)} non vérifiée`}</div>
      <p class="source-text ${a.abrogation?.abroge ? 'historique' : datee ? '' : 'non-verifie'}" ${a.langue === 'ar' ? 'dir="rtl"' : ''}>${esc(v.contenu || 'Texte indisponible.')}</p>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        ${a.lien_jo ? `<a class="link-btn" href="${esc(a.lien_jo)}" target="_blank" rel="noopener">PDF du Journal officiel</a>` : ''}
        <a class="link-btn" href="#/versions?article=${encodeURIComponent(a.article)}&date=${a.date}">Toutes les versions</a>
      </div>
    </div>
  </div>`;
}

/* ---------------------------------------------------------------- versions */
const ANNEE_MIN = 1990, ANNEE_MAX = new Date().getFullYear() + 1;
const toYear = (iso) => { const [y, m, d] = iso.split('-').map(Number); return y + (m - 1) / 12 + (d - 1) / 365; };
const pct = (y) => `${((Math.min(Math.max(y, ANNEE_MIN), ANNEE_MAX) - ANNEE_MIN) / (ANNEE_MAX - ANNEE_MIN) * 100).toFixed(2)}%`;
const clauses = (t) => (t || '').split(/\s*(?:;|:|\.\s|—|\s-\s)\s*/).map((s) => s.trim().replace(/\.$/, '')).filter((s) => s.length > 3);

async function viewVersions() {
  markActive('versions'); setCrumb('Versions historiques');
  const p = params();
  const suivis = await api('/api/versions-suivies');
  const article = p.get('article') && suivis.includes(p.get('article')) ? p.get('article') : suivis[0];
  const date = p.get('date') || '1995-03-01';
  const go = (a, d) => { location.hash = `#/versions?article=${encodeURIComponent(a)}&date=${d}`; };

  const [vs, cur] = await Promise.all([
    api(`/api/versions/${encodeURIComponent(article)}`),
    api(`/api/article/${encodeURIComponent(article)}?date=${date}`),
  ]);
  const segs = vs.map((v, i) => ({ debut: v.date_debut, fin: v.date_fin, label: `${v.date_debut.slice(0, 4)} · ${joli(v.texte_source)}`, cls: i % 2 ? 'background:#E2B44C;color:#1A1407' : 'background:#C9CFDB;color:#0B1222' }));
  const last = vs[vs.length - 1];
  if (last.date_fin) segs.push({ debut: last.date_fin, fin: null, label: `fin le ${frDate(last.date_fin)}`, cls: 'background:#2A3550;color:#C9CFDB' });

  const idx = vs.findIndex((v) => v.date_debut <= date && (!v.date_fin || date < v.date_fin));
  const prev = idx > 0 ? vs[idx - 1] : null, now = idx >= 0 ? vs[idx] : null;
  let diff = '<p class="hint">Pas de version précédente à comparer.</p>';
  if (prev && now) {
    const a = clauses(prev.contenu), b = clauses(now.contenu);
    diff = b.map((c) => `<div class="diff-line ${a.includes(c) ? '' : 'diff-add'}">${a.includes(c) ? '·' : '+'} ${esc(c)}</div>`).join('')
      + a.filter((c) => !b.includes(c)).map((c) => `<div class="diff-line diff-del">− ${esc(c)}</div>`).join('');
  } else if (!now && cur.abrogation?.abroge) {
    diff = `<div class="diff-line diff-del">− Article abrogé : ${esc(cur.abrogation.source_abrogation)}, effet le ${frDate(cur.abrogation.date_abrogation)}</div>`;
  }

  $('#view').innerHTML = `
  <h1 class="hero-title" style="font-size:30px">Que disait la loi à cette date ?</h1>
  <p class="hero-sub" style="margin-bottom:0">Une réponse juste est celle de la version en vigueur à la date des faits.</p>
  <div class="toolbar">
    ${suivis.map((a) => `<button class="pill ${a === article ? 'on' : ''}" data-a="${esc(a)}" type="button">Art. ${esc(a.split('/art:')[1])}</button>`).join('')}
    <span class="spacer"></span>
    <label for="vd">Date des faits</label><input id="vd" type="date" value="${date}" min="1990-01-01" style="min-height:40px;border:1px solid var(--line);border-radius:8px;padding:0 10px;font:inherit">
  </div>
  <section class="frise">
    <div class="frise-axis"><span>${ANNEE_MIN}</span><span>2000</span><span>2010</span><span>2020</span><span>${ANNEE_MAX}</span></div>
    <div class="frise-track">
      ${segs.map((s) => `<div class="seg" style="left:${pct(toYear(s.debut))};width:calc(${pct(s.fin ? toYear(s.fin) : ANNEE_MAX)} - ${pct(toYear(s.debut))});${s.cls}">${esc(s.label)}</div>`).join('')}
      <div class="cursor" style="left:${pct(toYear(date))}"></div>
    </div>
  </section>
  <div class="two">
    <div>${sourceCard(cur)}</div>
    <section class="card"><div class="eyebrow">Ce qui a changé</div>
      <h2 style="font:700 18px var(--display);margin:6px 0 10px">${prev && now ? `${frDate(prev.date_debut)} → ${frDate(now.date_debut)}` : 'Évolution'}</h2>
      ${diff}
      <p class="meta">Sources : ${vs.map((v) => `${esc(joli(v.texte_source))} (${esc(v.jo)})`).join(' · ')}</p>
    </section>
  </div>`;
  document.querySelectorAll('.pill[data-a]').forEach((b) => b.addEventListener('click', () => go(b.dataset.a, $('#vd').value || date)));
  $('#vd').addEventListener('change', (e) => e.target.value && go(article, e.target.value));
}

/* ---------------------------------------------------------------- code du travail */
const REL = {
  modifie: ['Modifié par', 'Modifie'], ajoute: ['Ajouté par', 'Ajoute'], abroge: ['Abrogé par', 'Abroge'],
  applique: ['Appliqué par', 'Pris en application de'], renvoie_a: ['Cité par', 'Renvoie à'], concerne: ['—', 'Notion'],
};
let codeData = null;
const numero = (id) => String(id).split('/art:')[1] || id;

async function viewCode() {
  markActive('code'); setCrumb('Code du travail');
  codeData ??= await api('/api/code');
  const p = params();
  const texte = p.get('texte') || 'loi:90-11';
  const filtre = p.get('f') || 'tous';
  const recherche = (p.get('q') || '').trim();
  const go = (changes) => {
    const n = new URLSearchParams({ texte, f: filtre, q: recherche, ...(p.get('article') ? { article: p.get('article') } : {}), ...changes });
    [...n.keys()].forEach((k) => !n.get(k) && n.delete(k));
    location.hash = `#/code?${n}`;
  };

  const norm = (t) => (t || '').toLowerCase().normalize('NFD').replace(/[̀-ًͯ-ْ]/g, '');
  const q = norm(recherche);
  const FILTRES = {
    tous: ['Tous', () => true],
    vigueur: ['En vigueur', (a) => a.statut !== 'abrogé'],
    abroges: ['Abrogés', (a) => a.statut === 'abrogé'],
    dates: ['Versions datées', (a) => a.datee],
    ecarts: ['Écart AR/FR', (a) => a.divergence_ar_fr],
  };
  const duTexte = codeData.articles.filter((a) => a.texte === texte);
  const liste = duTexte.filter(FILTRES[filtre]?.[1] || (() => true)).filter((a) => !q
    || norm(a.numero) === q.replace(/^art\.?\s*/, '') || norm(a.fr).includes(q) || norm(a.ar).includes(q)
    || norm(a.chapitre).includes(q) || norm(a.titre).includes(q));
  const choisi = codeData.articles.find((a) => a.id === p.get('article')) || liste[0] || null;

  // Regroupement Titre > Chapitre, dans l'ordre du texte.
  const groupes = [];
  for (const a of liste) {
    const t = a.titre || 'Titre non indiqué dans le corpus', c = a.chapitre || '';
    let g = groupes[groupes.length - 1];
    if (!g || g.titre !== t) groupes.push(g = { titre: t, chapitres: [] });
    let ch = g.chapitres[g.chapitres.length - 1];
    if (!ch || ch.nom !== c) g.chapitres.push(ch = { nom: c, articles: [] });
    ch.articles.push(a);
  }
  const marque = (a) => a.statut === 'abrogé' ? '<span class="mk bad" title="Abrogé"></span>'
    : a.divergence_ar_fr ? '<span class="mk warn" title="Écart AR/FR">≠</span>'
    : a.datee ? '<span class="mk ok" title="Versions datées">◷</span>' : '';

  $('#view').innerHTML = `
  <div class="code-layout">
    <aside class="code-index">
      <select id="c-texte" class="c-select">
        ${Object.entries(codeData.textes).map(([id, t]) => `<option value="${esc(id)}" ${id === texte ? 'selected' : ''}>${esc(joli(id))}${t.titre ? ' — ' + esc(t.titre).slice(0, 50) : ''}</option>`).join('')}
      </select>
      <input id="c-q" class="c-search" type="search" placeholder="N° d'article ou mot (FR / عربي)" value="${esc(recherche)}">
      <div class="c-filtres">${Object.entries(FILTRES).map(([k, [lbl]]) => `<button type="button" class="c-f ${k === filtre ? 'on' : ''}" data-f="${k}">${lbl}</button>`).join('')}</div>
      <div class="meta">${liste.length} article(s) sur ${duTexte.length}</div>
      <nav class="c-tree">
        ${groupes.map((g) => `<details open><summary>${esc(g.titre)}</summary>
          ${g.chapitres.map((ch) => `${ch.nom ? `<div class="c-chap">${esc(ch.nom)}</div>` : ''}
            <div class="c-arts">${ch.articles.map((a) => `<a href="#/code?${new URLSearchParams({ texte, f: filtre, q: recherche, article: a.id })}" class="c-art ${a.id === choisi?.id ? 'on' : ''} ${a.statut === 'abrogé' ? 'abroge' : ''}">${esc(a.numero)}${marque(a)}</a>`).join('')}</div>`).join('')}
        </details>`).join('') || '<p class="hint">Aucun article ne correspond.</p>'}
      </nav>
      <div class="c-legende"><span><span class="mk bad"></span> abrogé</span><span>≠ écart AR/FR</span><span>◷ versions datées</span></div>
    </aside>
    <section class="code-reader" id="c-reader">${choisi ? '<p class="hint">Chargement…</p>' : '<div class="card attente"><p><strong>Aucun article ne correspond.</strong> Changez le mot cherché ou le filtre.</p></div>'}</section>
  </div>`;

  $('#c-texte').addEventListener('change', (e) => go({ texte: e.target.value, article: '', f: 'tous' }));
  let timer;
  $('#c-q').addEventListener('input', (e) => { clearTimeout(timer); timer = setTimeout(() => go({ q: e.target.value, article: '' }), 350); });
  document.querySelectorAll('.c-f').forEach((b) => b.addEventListener('click', () => go({ f: b.dataset.f, article: '' })));
  if (recherche) { const i = $('#c-q'); i.focus(); i.setSelectionRange(i.value.length, i.value.length); }
  document.querySelector('.c-art.on')?.scrollIntoView({ block: 'nearest' });
  if (choisi) await lecteur(choisi);
}

async function lecteur(a) {
  const ab = a.statut === 'abrogé';
  const [liens, etat] = await Promise.all([
    api(`/api/liens/${encodeURIComponent(a.id)}`).catch(() => []),
    ab ? api(`/api/article/${encodeURIComponent(a.id)}`).catch(() => null) : null,
  ]);
  const effet = etat?.abrogation?.abroge ? etat.abrogation.date_abrogation : null;
  const surligne = (t) => { const q = (params().get('q') || '').trim(); return q.length > 2 && !/^\d/.test(q) ? esc(t).replace(new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), (m) => `<mark>${m}</mark>`) : esc(t); };
  const lien = (l) => {
    const [entrant, sortant] = REL[l.relation] || [l.relation, l.relation];
    const autre = l.autre.includes('/art:') && codeData.articles.some((x) => x.id === l.autre)
      ? `<a href="#/code?${new URLSearchParams({ texte: l.autre.split('/art:')[0], article: l.autre })}">${esc(joli(l.autre))}</a>`
      : esc(l.libelle || joli(l.autre));
    return `<li class="rel rel-${esc(l.relation)}"><span class="rel-k">${l.sens === 'entrant' ? entrant : sortant}</span> ${autre}
      <span class="meta">${l.date ? ' · texte du ' + frDate(l.date) : ''}${l.jo ? ' · ' + esc(l.jo) : ''}${l.relation === 'abroge' && effet ? ` · <strong>effet au ${frDate(effet)}</strong>` : ''}</span></li>`;
  };
  const prec = codeData.articles.filter((x) => x.texte === a.texte);
  const i = prec.findIndex((x) => x.id === a.id);
  const nav = (x, lbl) => x ? `<a class="link-btn" href="#/code?${new URLSearchParams({ texte: a.texte, article: x.id })}">${lbl}</a>` : '';

  $('#c-reader').innerHTML = `
    <div class="eyebrow">${esc(joli(a.texte))}${a.titre ? ' · ' + esc(a.titre) : ''}</div>
    <h1 class="hero-title" style="font-size:32px">Article ${esc(a.numero)}</h1>
    ${a.chapitre ? `<p class="hero-sub" style="margin-bottom:12px">${esc(a.chapitre)}</p>` : ''}
    <div class="steps" style="margin-bottom:14px">
      <span class="badge ${ab ? 'bad' : 'ok'}">${ab ? '⛔ abrogé' : 'en vigueur'}</span>
      <span class="badge ${a.datee ? 'ok' : 'warn'}">${a.datee ? '◷ versions datées' : 'édition non datée'}</span>
      ${a.divergence_ar_fr ? '<span class="badge warn">≠ écart AR/FR</span>' : ''}
      ${a.ar && a.ar_relu === false ? '<span class="badge warn">AR non relu</span>' : ''}
    </div>
    ${ab ? `<div class="alert bad" style="margin-bottom:14px">Cet article est abrogé${effet ? `, avec effet au <strong>${frDate(effet)}</strong>` : ''} : il n’est jamais présenté comme le droit actuel. Le texte ci-dessous est le texte historique.</div>` : ''}
    ${a.divergence_ar_fr ? `<div class="alert info" style="margin-bottom:14px"><strong>Écart AR/FR :</strong> ${esc(typeof a.divergence_ar_fr === 'string' ? a.divergence_ar_fr : 'les deux éditions ne disent pas la même chose (voir docs/ecarts_ar_fr.md).')}</div>` : ''}
    <div class="bilingue">
      <article class="langue-col"><div class="label">Français${a.fr_edition ? ' · édition ' + esc(a.fr_edition) : ''}</div>
        <p class="source-text">${a.fr ? surligne(a.fr) : '<span class="hint">Pas de texte français dans le corpus.</span>'}</p></article>
      <article class="langue-col" dir="rtl"><div class="label">العربية${a.ar_edition ? ' · طبعة ' + esc(a.ar_edition) : ''}</div>
        <p class="source-text" style="font-family:Amiri,serif;font-size:18px">${a.ar ? surligne(a.ar) : '<span class="hint">لا يوجد نص عربي في المدونة.</span>'}</p></article>
    </div>
    <section class="card" style="margin-top:16px"><div class="eyebrow">Liens juridiques (graphe)</div>
      ${liens.length ? `<ul class="rels">${liens.map(lien).join('')}</ul>` : '<p class="hint">Aucune relation modifie / ajoute / abroge / renvoie_a sur cet article.</p>'}
    </section>
    <div class="steps" style="margin-top:16px">
      ${a.datee ? `<a class="link-btn" href="#/versions?article=${encodeURIComponent(a.id)}">Voir la frise des versions</a>` : ''}
      <span class="spacer" style="flex:1"></span>
      ${nav(prec[i - 1], '← Art. ' + esc(prec[i - 1]?.numero))}${nav(prec[i + 1], 'Art. ' + esc(prec[i + 1]?.numero) + ' →')}
    </div>`;
}

/* ---------------------------------------------------------------- comparaison AR / FR */
const nombres = (t) => (String(t).match(/\d+/g) || []).map((n) => String(Number(n)));
const surligneNombres = (t, diff) => String(t).split(/(\d+)/).map((x, i) => i % 2 ? `<mark class="${diff.has(String(Number(x))) ? 'num diff' : 'num'}">${x}</mark>` : esc(x)).join('');

async function viewEcarts() {
  markActive('ecarts'); setCrumb('Comparaison AR / FR');
  const d = await api('/api/ecarts');
  const choisi = params().get('article');
  const total = 158;
  const maxLot = Math.max(...d.lots.map((l) => Number(l['Articles vérifiés']) || 0), 1);

  const carte = (e) => {
    const na = nombres(e.ar), nf = nombres(e.fr);
    const seulAr = [...new Set(na.filter((n) => !nf.includes(n)))], seulFr = [...new Set(nf.filter((n) => !na.includes(n)))];
    const diff = new Set([...seulAr, ...seulFr]);
    return `<article class="ecart ${e.article === choisi ? 'focus' : ''}" id="e-${esc(e.numero)}">
      <header class="ecart-head">
        <div><span class="ecart-num">Art. ${esc(e.numero)}</span><span class="ecart-objet">${esc(e.objet)}</span></div>
        <div class="ecart-delta">
          <span title="Nombres propres à l'édition arabe">AR : <b>${seulAr.join(' · ') || '—'}</b></span>
          <span class="neq">≠</span>
          <span title="Nombres propres à l'édition française">FR : <b>${seulFr.join(' · ') || '—'}</b></span>
        </div>
      </header>
      <div class="bilingue ecart-body">
        <div class="langue-col"><div class="label">Français · JO p. ${esc(e.page_fr)}</div>
          <p class="source-text">« ${surligneNombres(e.fr, diff)} »</p></div>
        <div class="langue-col" dir="rtl"><div class="label">العربية · ص. ${esc(e.page_ar)}</div>
          <p class="source-text" style="font-family:Amiri,serif;font-size:18px">« ${surligneNombres(e.ar, diff)} »</p></div>
      </div>
      <div class="ecart-lecture"><span class="label">Lecture</span><p>${esc(e.lecture)}</p></div>
      <footer class="steps"><a class="link-btn" href="#/code?${new URLSearchParams({ texte: 'loi:90-11', article: e.article })}">Ouvrir l’article dans le Code</a></footer>
    </article>`;
  };

  $('#view').innerHTML = `
  <div class="eyebrow">Loi 90-11 · ${esc(d.jo)}</div>
  <h1 class="hero-title" style="font-size:32px">Deux éditions, un même Journal officiel</h1>
  <p class="hero-sub" style="margin-bottom:18px">Là où l’arabe et le français ne donnent pas le même nombre, le système cite les deux et le signale, sans choisir en silence.</p>
  <section class="kpis">
    <div class="kpi"><b>${d.verifies}</b><span>articles vérifiés sur ${total}<br>(ceux qui contiennent des nombres)</span></div>
    <div class="kpi bad"><b>${d.ecarts.length}</b><span>écarts constatés<br>relus sur l’image des deux PDF</span></div>
    <div class="kpi"><b>${d.lots.length}</b><span>lots, un par membre<br>de l’équipe</span></div>
    <div class="kpi-links"><a class="link-btn" href="${esc(d.pdf_fr)}" target="_blank" rel="noopener">PDF français</a><a class="link-btn" href="${esc(d.pdf_ar)}" target="_blank" rel="noopener">PDF arabe</a></div>
  </section>
  <div class="ecarts-layout">
    <div class="ecarts-list">
      <nav class="ecart-nav">${d.ecarts.map((e) => `<a href="#/ecarts?article=${encodeURIComponent(e.article)}" class="c-art ${e.article === choisi ? 'on' : ''}">Art. ${esc(e.numero)}</a>`).join('')}</nav>
      ${d.ecarts.map(carte).join('')}
    </div>
    <aside class="ecarts-side">
      <section class="card"><div class="eyebrow">Avancement par lot</div>
        ${d.lots.map((l) => `<div class="lot">
          <div class="lot-top"><span>Lot ${esc(l.Lot)} · art. ${esc(l.Articles)}</span><span class="meta">${esc(l['Relu par'])}</span></div>
          <div class="lot-bar"><i style="width:${(Number(l['Articles vérifiés']) || 0) / maxLot * 100}%"></i></div>
          <div class="meta">${esc(l['Articles vérifiés'])} vérifiés · écarts : ${esc(l['Écarts'])}</div></div>`).join('')}
      </section>
      <section class="card"><div class="eyebrow">Méthode</div>
        <p class="hint" style="margin:6px 0 0">Un script repère les articles qui contiennent des nombres (délais, durées, seuils, dates), puis chaque article est relu à l’œil sur les deux PDF. On parle d’<strong>écart constaté</strong> : on ne juge pas quelle édition est fautive, sauf quand le texte le montre.</p>
      </section>
      ${d.limites.length ? `<section class="card"><div class="eyebrow">Limites</div><ul class="hint" style="margin:6px 0 0;padding-inline-start:18px">${d.limites.map((l) => `<li>${esc(l.replace(/\*\*/g, ''))}</li>`).join('')}</ul></section>` : ''}
    </aside>
  </div>`;
  if (choisi) document.getElementById(`e-${choisi.split('/art:')[1]}`)?.scrollIntoView({ block: 'start', behavior: 'smooth' });
}

/* ---------------------------------------------------------------- graphe juridique */
const COUL_CLASSE = { Texte: '#0B1222', Article: '#E2B44C', Notion: '#2E7D5B', Version: '#9AA3B2' };
const COUL_REL = { modifie: '#B8860B', ajoute: '#2E7D5B', abroge: '#B03A2E', applique: '#3A5F8F', renvoie_a: '#6B6F78', concerne: '#2E7D5B', contient: '#C9CFDB', a_version: '#C9CFDB' };
const etiquette = (x) => x.classe === 'Article' ? `${x.id.split('/art:')[0].replace(/^loi:/, '').replace(/^ord:/, 'Ord. ').replace(/^const:/, 'Const. ')} · ${x.numero}`
  : x.classe === 'Notion' ? (x.libelle_fr || x.id.replace('notion:', ''))
  : x.classe === 'Version' ? `${x.langue || ''} ${x.edition || ''}` : joli(x.id);
let grapheStats = null;

function disposer(noeuds, relations, centre, L, H) {
  const pos = new Map(noeuds.map((x, i) => {
    const a = (i / noeuds.length) * Math.PI * 2;
    return [x.id, x.id === centre ? { x: L / 2, y: H / 2 } : { x: L / 2 + Math.cos(a) * 200, y: H / 2 + Math.sin(a) * 160 }];
  }));
  const liens = relations.filter((r) => pos.has(r.source) && pos.has(r.cible));
  for (let it = 0; it < 320; it++) {
    const f = new Map(noeuds.map((x) => [x.id, { x: 0, y: 0 }]));
    for (let i = 0; i < noeuds.length; i++) for (let j = i + 1; j < noeuds.length; j++) {
      const a = pos.get(noeuds[i].id), b = pos.get(noeuds[j].id);
      let dx = a.x - b.x, dy = a.y - b.y; const d2 = Math.max(dx * dx + dy * dy, 25), k = 5200 / d2, d = Math.sqrt(d2);
      dx /= d; dy /= d;
      f.get(noeuds[i].id).x += dx * k; f.get(noeuds[i].id).y += dy * k; f.get(noeuds[j].id).x -= dx * k; f.get(noeuds[j].id).y -= dy * k;
    }
    for (const r of liens) {
      const a = pos.get(r.source), b = pos.get(r.cible), dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, k = (d - 130) * 0.04;
      f.get(r.source).x += dx / d * k; f.get(r.source).y += dy / d * k; f.get(r.cible).x -= dx / d * k; f.get(r.cible).y -= dy / d * k;
    }
    const t = 1 - it / 320;
    for (const x of noeuds) {
      if (x.id === centre) continue;
      const p = pos.get(x.id), v = f.get(x.id);
      v.x += (L / 2 - p.x) * 0.004; v.y += (H / 2 - p.y) * 0.006;
      p.x = Math.min(L - 40, Math.max(40, p.x + Math.max(-12, Math.min(12, v.x)) * t));
      p.y = Math.min(H - 30, Math.max(30, p.y + Math.max(-12, Math.min(12, v.y)) * t));
    }
  }
  // Remplir le cadre : on étire la disposition sur toute la surface disponible.
  const xs = [...pos.values()].map((q) => q.x), ys = [...pos.values()].map((q) => q.y);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const sx = Math.min(3, (L - 160) / Math.max(x1 - x0, 1)), sy = Math.min(3, (H - 120) / Math.max(y1 - y0, 1));
  for (const q of pos.values()) { q.x = L / 2 + (q.x - (x0 + x1) / 2) * sx; q.y = H / 2 + (q.y - (y0 + y1) / 2) * sy; }
  return pos;
}

async function viewGraphe() {
  markActive('graphe'); setCrumb('Graphe juridique');
  grapheStats ??= await api('/api/graphe/stats');
  const p = params();
  const centre = p.get('id') || (grapheStats.articles.includes('loi:90-11/art:12') ? 'loi:90-11/art:12' : grapheStats.articles[0]);
  const prof = Number(p.get('p') || 1), avecV = p.get('v') === '1';
  const go = (ch) => { const n = new URLSearchParams({ id: centre, p: prof, v: avecV ? 1 : 0, ...ch }); location.hash = `#/graphe?${n}`; };
  const g = await api(`/api/graphe/voisinage/${encodeURIComponent(centre)}?profondeur=${prof}&versions=${avecV}`);
  const L = 900, H = 600, pos = disposer(g.noeuds, g.relations, centre, L, H);
  const parId = new Map(g.noeuds.map((x) => [x.id, x]));
  const c = parId.get(centre);

  const forme = (x) => {
    const { x: X, y: Y } = pos.get(x.id), col = COUL_CLASSE[x.classe] || '#888', on = x.id === centre;
    const ab = x.statut === 'abrogé' ? ' stroke-dasharray="3 2"' : '', st = on ? 'stroke="#0B1222" stroke-width="3"' : 'stroke="#FFFDF8" stroke-width="2"';
    const shape = x.classe === 'Texte' ? `<rect x="${X - 16}" y="${Y - 11}" width="32" height="22" rx="4" fill="${col}" ${st}${ab}/>`
      : x.classe === 'Notion' ? `<path d="M${X} ${Y - 13}L${X + 13} ${Y}L${X} ${Y + 13}L${X - 13} ${Y}Z" fill="${col}" ${st}/>`
      : `<circle cx="${X}" cy="${Y}" r="${x.classe === 'Version' ? 7 : on ? 15 : 11}" fill="${x.statut === 'abrogé' ? '#E9C3BD' : col}" ${st}${ab}/>`;
    return `<g class="g-noeud" data-id="${esc(x.id)}" tabindex="0"><title>${esc(x.id)}${x.statut ? ' — ' + esc(x.statut) : ''}</title>${shape}
      <text x="${X}" y="${Y + (x.classe === 'Version' ? 18 : 27)}" text-anchor="middle" class="g-lbl ${on ? 'on' : ''}">${esc(etiquette(x))}</text></g>`;
  };
  const arete = (r) => {
    const a = pos.get(r.source), b = pos.get(r.cible), col = COUL_REL[r.relation] || '#999';
    const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, ex = b.x - dx / d * 16, ey = b.y - dy / d * 16;
    const lbl = g.relations.length <= 45 && !['a_version', 'contient'].includes(r.relation)
      ? `<text x="${(a.x + b.x) / 2}" y="${(a.y + b.y) / 2 - 4}" text-anchor="middle" class="g-rel" fill="${col}">${esc(r.relation)}</text>` : '';
    return `<line x1="${a.x}" y1="${a.y}" x2="${ex}" y2="${ey}" stroke="${col}" stroke-width="${r.relation === 'abroge' ? 2.4 : 1.6}" ${r.relation === 'renvoie_a' ? 'stroke-dasharray="5 4"' : ''} marker-end="url(#fl-${esc(r.relation)})"><title>${esc(joli(r.source))} —${esc(r.relation)}→ ${esc(joli(r.cible))}${r.date ? ' · ' + frDate(r.date) : ''}</title></line>${lbl}`;
  };
  const relsCentre = g.relations.filter((r) => r.source === centre || r.cible === centre);

  $('#view').innerHTML = `
  <div class="eyebrow">Graphe de connaissances · ontologie 1.2</div>
  <h1 class="hero-title" style="font-size:30px">Comment les textes se répondent</h1>
  <p class="hero-sub" style="margin-bottom:16px">Chaque flèche est une relation du graphe : un texte qui modifie, ajoute, abroge ou applique un article.</p>
  <div class="kpis compact">${Object.entries(grapheStats.classes).map(([k, v]) => `<div class="kpi"><b>${v}</b><span>${esc(k)}</span></div>`).join('')}
    <div class="kpi"><b>${Object.values(grapheStats.relations).reduce((a, b) => a + b, 0)}</b><span>relations</span></div></div>
  <div class="toolbar">
    <input id="g-q" list="g-list" class="c-search" style="max-width:320px" placeholder="Aller à un article (ex. loi:90-11/art:73-4)" value="${esc(centre)}">
    <datalist id="g-list">${grapheStats.articles.map((a) => `<option value="${esc(a)}">`).join('')}</datalist>
    <span class="label">Profondeur</span>${[1, 2].map((k) => `<button class="c-f ${k === prof ? 'on' : ''}" data-p="${k}" type="button">${k}</button>`).join('')}
    <label class="hint" style="display:flex;gap:6px;align-items:center"><input type="checkbox" id="g-v" ${avecV ? 'checked' : ''}> montrer les versions</label>
  </div>
  <div class="graphe-layout">
    <section class="graphe-canvas card">
      <svg viewBox="0 0 ${L} ${H}" role="img" aria-label="Voisinage de ${esc(centre)} dans le graphe">
        <defs>${Object.entries(COUL_REL).map(([k, col]) => `<marker id="fl-${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${col}"/></marker>`).join('')}</defs>
        ${g.relations.map(arete).join('')}${g.noeuds.map(forme).join('')}
      </svg>
      <div class="g-legende">
        ${Object.entries(COUL_CLASSE).map(([k, col]) => `<span><i style="background:${col}"></i>${k}</span>`).join('')}
        <span class="sep"></span>${['modifie', 'ajoute', 'abroge', 'applique', 'renvoie_a'].map((k) => `<span><i class="trait" style="background:${COUL_REL[k]}"></i>${k}</span>`).join('')}
      </div>
      <p class="hint" style="margin:6px 6px 0">La flèche va du texte qui agit vers l’article concerné (ex. Ord. 96-21, art. 2 <b>modifie</b> → art. 12). La profondeur 2 ajoute au dessin les voisins des voisins ; la liste à droite reste celle du nœud central. Les nœuds « Version » sont des éditions du texte (langue + année), pas forcément la version applicable à une date : pour cela, voir Versions historiques.</p>
      ${g.tronque ? '<p class="hint">Affichage limité à 90 nœuds.</p>' : ''}
    </section>
    <aside class="card graphe-side">
      <div class="eyebrow">${esc(c?.classe || '')}</div>
      <h2 style="font:700 20px var(--display);margin:4px 0 6px">${esc(c ? (c.classe === 'Article' ? joli(c.id) : etiquette(c)) : centre)}</h2>
      ${c?.chapitre ? `<p class="hint" style="margin:0 0 8px">${esc(c.chapitre)}</p>` : ''}
      <div class="steps">${c?.statut ? `<span class="badge ${c.statut === 'abrogé' ? 'bad' : 'ok'}">${esc(c.statut)}</span>` : ''}${c?.divergence_ar_fr ? '<span class="badge warn">≠ écart AR/FR</span>' : ''}</div>
      <div class="label" style="margin-top:14px">Relations (${relsCentre.length})</div>
      <ul class="rels">${relsCentre.map((r) => { const autre = r.source === centre ? r.cible : r.source; return `<li class="rel rel-${esc(r.relation)}">
        <span class="rel-k">${r.source === centre ? esc(r.relation) + ' →' : '← ' + esc(r.relation)}</span>
        <a href="#/graphe?${new URLSearchParams({ id: autre, p: prof, v: avecV ? 1 : 0 })}">${esc(parId.get(autre)?.classe === 'Version' ? etiquette(parId.get(autre)) : joli(autre))}</a>
        ${r.date ? `<span class="meta"> · ${frDate(r.date)}</span>` : ''}</li>`; }).join('') || '<li class="hint">Aucune relation.</li>'}</ul>
      ${c?.classe === 'Article' ? `<div class="steps" style="margin-top:12px"><a class="link-btn" href="#/code?${new URLSearchParams({ texte: centre.split('/art:')[0], article: centre })}">Lire l’article</a></div>` : ''}
      <p class="meta" style="margin-top:14px">Cliquez sur un nœud pour le placer au centre.</p>
    </aside>
  </div>`;

  document.querySelectorAll('.g-noeud').forEach((el) => {
    const ouvrir = () => go({ id: el.dataset.id });
    el.addEventListener('click', ouvrir);
    el.addEventListener('keydown', (e) => e.key === 'Enter' && ouvrir());
  });
  $('#g-q').addEventListener('change', (e) => grapheStats.articles.includes(e.target.value.trim()) && go({ id: e.target.value.trim() }));
  document.querySelectorAll('[data-p]').forEach((b) => b.addEventListener('click', () => go({ p: b.dataset.p })));
  $('#g-v').addEventListener('change', (e) => go({ v: e.target.checked ? 1 : 0 }));
}

/* ---------------------------------------------------------------- qualité du système */
const LIB_Q = { KARIM: 'Cas Karim', CQ4: 'Décrets d’application', CQ5: 'Articles sur le préavis', CQ6: 'Renvois à l’art. 73', CQ7: 'Art. 87 bis en vigueur ?', CQ8: 'Version arabe relue (art. 22)', CQ9: 'Constitution : droit de grève', Q21: 'CDD en mars 1995', Q25: 'Durée du travail en 1996 (AR)', Q28: 'Art. 87 bis en juin 2016' };
const pc = (x) => (x === undefined || x === null ? '—' : `${Math.round(x * 100)} %`);
const juge = (v) => v === true ? '<span class="badge ok">✓ correcte</span>' : v === false ? '<span class="badge bad">✗ non</span>' : '<span class="badge warn">—</span>';

async function viewQualite() {
  markActive('qualite'); setCrumb('Qualité du système');
  const d = await api('/api/qualite');
  const R = d.raisonnement;
  const B = d.comparaison_brute || {};

  const comparaisonBrute = B.disponible ? `
    <div class="card" style="margin-top:14px">
      <p><b>Comparaison des réponses enregistrées</b></p>
      <p class="meta">
        Modèle : ${esc(B.model || "?")} · Prompt : ${esc(B.prompt_version || "?")}
        · ${esc(B.date_execution || "")}
      </p>
      <p class="meta">
        ${B.nombre_questions} questions · ${B.nombre_cache_hits_systeme} réponses système issues du cache
        · ${B.nombre_appels_llm_seul} appels LLM seul durant cette exécution.
      </p>
      ${B.questions.map((q) => `
        <details style="border-top:1px solid var(--border, #ddd);padding:12px 0">
          <summary style="cursor:pointer">
            <b>${esc(q.id)}</b> · ${esc(LIB_Q[q.id] || "")}
            <span class="meta"> · ${q.llm_applicable ? "Comparaison disponible" : "LLM seul non applicable"}</span>
          </summary>
          <p class="hint">${esc(q.question || "")}</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px">
            <div>
              <b>Système Jurideazor</b>
              <div class="meta">Statut : ${esc(q.systeme?.statut || "?")} | Cache : ${q.systeme?.cache_hit ? "oui" : "non"}</div>
              <pre style="white-space:pre-wrap;overflow-wrap:anywhere;max-height:480px;overflow:auto;padding:12px;background:var(--surface,#f5f5f5);border-radius:8px;font:inherit;font-size:13px">${esc(q.systeme?.answer || "Aucune réponse enregistrée.")}</pre>
            </div>
            <div>
              <b>LLM seul, sans documents</b>
              <div class="meta">Statut : ${esc(q.llm_seul?.statut || "?")}</div>
              ${q.llm_applicable
                ? `<pre style="white-space:pre-wrap;overflow-wrap:anywhere;max-height:480px;overflow:auto;padding:12px;background:var(--surface,#f5f5f5);border-radius:8px;font:inherit;font-size:13px">${esc(q.llm_seul?.answer || "Aucune réponse enregistrée.")}</pre>`
                : `<p class="hint">${esc(q.llm_seul?.raison || "Question non applicable au LLM seul.")}</p>`}
            </div>
          </div>
        </details>
      `).join("")}
    </div>`
  : `<p class="hint">Aucun fichier de comparaison brute disponible.</p>`;

  const score = (titre, { k, n }, cls, note) => `<div class="score ${cls}">
    <div class="label">${titre}</div><b>${k}<small> / ${n}</small></b>
    <div class="score-bar"><i style="width:${n ? k / n * 100 : 0}%"></i></div><div class="meta">${note}</div></div>`;

  const raisonnement = R.disponible ? `
    <div class="scores">
      ${score('Système (graphe + règles + LLM)', R.systeme, 'sys', 'réponses jugées correctes')}
      ${score('LLM seul, sans documents', R.llm_seul, 'llm', 'CQ8 non posée (propriété du corpus)')}
      ${score('Accord des deux correctrices', R.accord, 'acc', 'jugements identiques avant discussion')}
    </div>
    <div class="table-card card"><table class="qtable">
      <tr><th>Question</th><th>Système</th><th>LLM seul</th><th>Commentaire</th></tr>
      ${R.questions.map((q) => `<tr>
        <td><a href="#/reponse?id=${esc(q.id)}"><b>${esc(q.id)}</b></a><div class="meta">${esc(LIB_Q[q.id] || '')}</div>${q.version_retenue ? `<div class="meta">Version : ${esc(q.version_retenue)}</div>` : ''}</td>
        <td>${juge(q.systeme?.correcte)}${(q.desaccords || []).includes('systeme') ? '<div class="meta">désaccord discuté</div>' : ''}</td>
        <td>${q.llm_seul ? juge(q.llm_seul.correcte) : '<span class="meta">non posée</span>'}${(q.desaccords || []).includes('llm_seul') ? '<div class="meta">désaccord discuté</div>' : ''}</td>
        <td class="hint">${esc([q.systeme?.commentaire, q.llm_seul?.commentaire && 'LLM seul : ' + q.llm_seul.commentaire].filter(Boolean).join(' · '))}</td></tr>`).join('')}
    </table></div>
    <p class="meta">Correctrices : ${esc((R.correctrices || []).join(', ') || '—')} · modèle ${esc(R.modele || '—')} · prompt ${esc(R.prompt_version || '—')} · ${esc(R.date || '')}</p>`
  : `<div class="card attente">
      <p><strong>Correction en cours.</strong> Les 10 questions sont corrigées avec la grille (<code>docs/grille_evaluation.md</code>) par deux correctrices indépendantes. Les résultats s’afficheront ici dès que <code>eval/resultats/correction_raisonnement.json</code> sera dans le dépôt.</p>
      <div class="attente-q">${R.questions.map((q) => `<a class="chip" href="#/reponse?id=${esc(q)}" title="Voir la réponse du système"><span class="tag">${esc(q)}</span>${esc(LIB_Q[q] || '')}</a>`).join('')}</div>
    </div>`;

  const meth = Object.keys(d.recherche);
  const NOMS_M = { bm25: 'BM25 (mots)', semantic: 'Sémantique (embeddings)' };
  const lignesM = [['hit', `Hit@${d.k}`, 'la bonne référence est dans les 5 premiers'], ['recall', `Recall@${d.k}`, 'part des références retrouvées'], ['mrr', 'MRR', 'rang moyen de la première bonne référence'], ['vrais_refus', 'Refus hors corpus', 'questions hors sujet correctement refusées'], ['faux_refus', 'Refus à tort', 'questions du corpus refusées (plus bas = mieux)']];
  const barre = (v, cle) => `<div class="mbar ${cle === 'faux_refus' ? 'inv' : ''}"><i style="width:${(v ?? 0) * 100}%"></i><span>${v === undefined ? '—' : cle === 'mrr' ? v.toFixed(2) : pc(v)}</span></div>`;
  const recherche = meth.length ? `
    <div class="table-card card"><table class="qtable mtable">
      <tr><th>Mesure</th>${meth.map((m) => `<th>${NOMS_M[m] || m}</th>`).join('')}</tr>
      ${lignesM.map(([cle, nom, aide]) => `<tr><td><b>${nom}</b><div class="meta">${aide}</div></td>${meth.map((m) => `<td>${barre(d.recherche[m].global[cle], cle)}</td>`).join('')}</tr>`).join('')}
      ${['ar', 'fr'].filter((lg) => meth.some((m) => d.recherche[m].par_langue[lg])).map((lg) => `<tr><td><b>Hit@${d.k} · questions ${lg === 'ar' ? 'en arabe' : 'en français'}</b><div class="meta">n = ${d.recherche[meth[0]].par_langue[lg]?.n ?? '—'}</div></td>${meth.map((m) => `<td>${barre(d.recherche[m].par_langue[lg]?.hit, 'hit')}</td>`).join('')}</tr>`).join('')}
    </table></div>
    <p class="meta">Résultats enregistrés, lus dans <code>eval/resultats/&lt;méthode&gt;.json</code> (produits par <code>python eval/run_eval.py</code>) : ils ne sont pas recalculés à l’ouverture de la page.<br>${meth.map((m) => `${NOMS_M[m] || m} : ${d.recherche[m].global.n} questions du corpus + ${d.recherche[m].global.n_hors} hors corpus, calculé le ${frDate(d.recherche[m].date)}${d.recherche[m].rates.length ? ` · non trouvées : ${d.recherche[m].rates.join(', ')}` : ''}`).join('<br>')}</p>`
    : '<p class="hint">Aucun résultat de recherche (<code>eval/resultats/bm25.json</code>, <code>semantic.json</code>). Lancer <code>python eval/run_eval.py</code>.</p>';

  $('#view').innerHTML = `
  <div class="eyebrow">Évaluation · mesurer ce que le système donne</div>
  <h1 class="hero-title" style="font-size:30px">Est-ce que les réponses sont justes ?</h1>
  <p class="hero-sub" style="margin-bottom:18px">Chaque chiffre vient d’un fichier de résultats du dépôt. Rien n’est saisi à la main dans l’interface.</p>
  <section class="q-section"><div class="q-head"><span class="q-num">1</span><div><h2>Raisonnement : système contre LLM seul</h2><p class="hint">Même modèle, même question, même grille. Une réponse est correcte si tous les éléments obligatoires sont présents et sans erreur grave (mauvaise version, article abrogé présenté comme en vigueur, chiffre inventé, droit d’un autre pays).</p></div></div>${raisonnement}</section>
  <section class="q-section"><div class="q-head"><span class="q-num">1 bis</span><div><h2>Comparaison des réponses brutes</h2><p class="hint">Réponses réellement enregistrées : système avec son corpus et ses chaînes de raisonnement, contre LLM seul sans documents. Cette comparaison ne constitue pas une correction de justesse.</p></div></div>${comparaisonBrute}</section>
  <section class="q-section"><div class="q-head"><span class="q-num">2</span><div><h2>Recherche des articles</h2><p class="hint">Sur <code>eval/questions.json</code> : retrouver les articles de référence et refuser les questions hors corpus.</p></div></div>${recherche}</section>
  <section class="q-section"><div class="q-head"><span class="q-num">3</span><div><h2>Ce que ces chiffres ne disent pas</h2></div></div>
    <ul class="hint limites">
      <li>n = 10 questions pour le raisonnement : un résultat indicatif, pas une précision statistique.</li>
      <li>Les correctrices voient quelle réponse vient du système (format a/b/c/d) : la correction n’est pas à l’aveugle.</li>
      <li>Pour les questions datées, l’article et la date des faits viennent de l’annotation de la question, pas d’une recherche automatique.</li>
      <li>Le système informe ; il ne remplace pas un avocat.</li>
    </ul></section>`;
}

/* ---------------------------------------------------------------- routeur */
async function route() {
  const path = location.hash.replace(/^#\/?/, '').split('?')[0];
  try {
    if (path === 'reponse') await viewReponse();
    else if (path === 'versions') await viewVersions();
    else if (path === 'code') await viewCode();
    else if (path === 'ecarts') await viewEcarts();
    else if (path === 'graphe') await viewGraphe();
    else if (path === 'qualite') await viewQualite();
    else viewAccueil();
  } catch (e) {
    $('#view').innerHTML = `<div class="error">${esc(e.message)}</div>`;
  }
  if (path !== 'code' && !(path === 'ecarts' && params().get('article'))) window.scrollTo(0, 0);
}

async function init() {
  renderRecents();
  $('#btn-lang').addEventListener('click', () => {
    state.langue = state.langue === 'fr' ? 'ar' : 'fr';
    $('#btn-lang').textContent = state.langue === 'fr' ? 'العربية' : 'Français';
  });
  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); location.hash = '#/'; setTimeout(() => $('#q')?.focus(), 0); }
  });
  try {
    const s = await api('/api/sante');
    $('#corpus').innerHTML = `<span class="dot"></span>Corpus chargé<br>${s.classes.Article || 0} articles · ${s.versions_datees} versions datées · ${s.relations} relations`;
  } catch (e) {
    $('#corpus').innerHTML = `<span class="dot" style="background:#C0392B"></span>API indisponible`;
  }
  window.addEventListener('hashchange', route);
  route();
}
init();
