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
  const titre = exemple ? exemple.texte : q;
  setCrumb(titre.length > 60 ? titre.slice(0, 60) + '…' : titre);
  addRecent(titre, location.hash);

  const ar = r.langue === 'ar';
  const markdown = r.reponse ?? [
    `**a) Réponse courte**\n\n${r.reponse_courte ?? ''}`, `**b) Explication simple**\n\n${r.explication ?? ''}`,
    `**d) Niveau de confiance et limites**\n\n${r.confiance ?? ''}\n\n${(r.limites || []).map((l) => `- ${l}`).join('\n')}`,
  ].join('\n\n');
  const html = (window.marked && window.DOMPurify ? DOMPurify.sanitize(marked.parse(markdown)) : miniMarkdown(markdown))
    .replace(/<table>/g, '<div class="table-wrap"><table>').replace(/<\/table>/g, '</table></div>');
  const citations = r.citations || [];
  const trace = r.trace || [];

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
  const label = t.texte.length > 44 ? t.texte.slice(0, 44) + '…' : t.texte;
  return `<span class="step ${t.ok ? '' : 'warn'}" title="${esc(t.texte + (t.detail ? ' — ' + t.detail : ''))}">${t.ok ? '✓' : '⚠'} ${esc(label)}</span>`;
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
    <div class="source-head"><span>Article ${esc(a.numero)} · ${esc(joli(a.texte))}</span>${badge}</div>
    <div class="source-body">
      <div class="meta">${meta}</div>
      ${a.abrogation?.abroge ? `<div class="alert bad">Abrogé le ${frDate(a.abrogation.date_abrogation)} par ${esc(a.abrogation.source_abrogation)}${a.abrogation.origine_date ? ` (${esc(a.abrogation.origine_date)})` : ''}. Ne pas l’appliquer comme règle actuelle.</div>` : ''}
      ${a.divergence_ar_fr ? `<div class="alert info">🔀 Écart constaté entre l’édition arabe et l’édition française : ${esc(a.divergence_ar_fr)}</div>` : ''}
      <p class="source-text" ${a.langue === 'ar' ? 'dir="rtl"' : ''}>${esc(v.contenu || 'Texte indisponible.')}</p>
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
  const choisi = codeData.articles.find((a) => a.id === p.get('article')) || liste[0] || duTexte[0];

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
    <section class="code-reader" id="c-reader">${choisi ? '<p class="hint">Chargement…</p>' : '<p class="hint">Aucun article.</p>'}</section>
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
  const liens = await api(`/api/liens/${encodeURIComponent(a.id)}`).catch(() => []);
  const ab = a.statut === 'abrogé';
  const surligne = (t) => { const q = (params().get('q') || '').trim(); return q.length > 2 && !/^\d/.test(q) ? esc(t).replace(new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), (m) => `<mark>${m}</mark>`) : esc(t); };
  const lien = (l) => {
    const [entrant, sortant] = REL[l.relation] || [l.relation, l.relation];
    const autre = l.autre.includes('/art:') && codeData.articles.some((x) => x.id === l.autre)
      ? `<a href="#/code?${new URLSearchParams({ texte: l.autre.split('/art:')[0], article: l.autre })}">${esc(joli(l.autre))}</a>`
      : esc(l.libelle || joli(l.autre));
    return `<li class="rel rel-${esc(l.relation)}"><span class="rel-k">${l.sens === 'entrant' ? entrant : sortant}</span> ${autre}
      <span class="meta">${l.date ? ' · ' + frDate(l.date) : ''}${l.jo ? ' · ' + esc(l.jo) : ''}</span></li>`;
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
    ${ab ? '<div class="alert bad" style="margin-bottom:14px">Cet article est abrogé : il n’est jamais présenté comme le droit actuel.</div>' : ''}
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

/* ---------------------------------------------------------------- routeur */
async function route() {
  const path = location.hash.replace(/^#\/?/, '').split('?')[0];
  try {
    if (path === 'reponse') await viewReponse();
    else if (path === 'versions') await viewVersions();
    else if (path === 'code') await viewCode();
    else viewAccueil();
  } catch (e) {
    $('#view').innerHTML = `<div class="error">${esc(e.message)}</div>`;
  }
  if (path !== 'code') window.scrollTo(0, 0);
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
