/* Kern der Oberfläche. Brücke zu Python, Sprache, Namen, Bausteine, Seitenwechsel ohne Neuladen.
   Texte stehen als §Schlüssel§ in den Vorlagen, Werte dahinter mit §Text {n}|n=3§. Der Schlüssel ist der deutsche Text,
   angezeigt wird immer der Eintrag aus sprache/de.json oder en.json. */
'use strict';
const S = {};            // Seiten, Name -> {nav, art, html(d), nach(wurzel, d)}
const Z = {seite: 'Menue', param: {}, sprache: 'de', texte: {}, kat: null, d: null, fehlt: new Set()};
function seite(name, opt, html, nach) { S[name] = {name, art: 'spiel', nav: name, ...opt, html, nach}; }

/* ---------- Brücke ---------- */
async function py(fn, ...args) {
  if (window.KTBROWSER) return await window.KTBROWSER(fn, ...args);   // Fassung für den Browser
  if (window.pywebview && window.pywebview.api) return await window.pywebview.api[fn](...args);
  const r = await fetch('/api/' + fn, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(args)});
  if (!r.ok) throw new Error(fn + ' ' + r.status + ' ' + (await r.text()).slice(0, 400));
  return await r.json();
}

/* ---------- Sprache ---------- */
const MON = {de: ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'],
             en: ['January','February','March','April','May','June','July','August','September','October','November','December']};
const TAG = {de: ['So','Mo','Di','Mi','Do','Fr','Sa'], en: ['Sun','Mon','Tue','Wed','Thu','Fri','Sat']};
function esc(x) { return String(x ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;').replace(/§/g, '&sect;').replace(/\|/g, '&#124;'); }
function t(k, werte) {
  let x = Z.texte[k];
  if (x === undefined) { if (!Z.fehlt.has(k)) { Z.fehlt.add(k); console.error('fehlender Schlüssel ' + k); } x = k; }
  if (werte) for (const [a, b] of Object.entries(werte)) x = x.replaceAll('{' + a + '}', b);
  return x;
}
function tt(html) {
  return html.replace(/§([^§|]+)(?:\|([^§]*))?§/g, (_, k, w) => {
    if (!w) return t(k);
    const o = {}; w.split('|').forEach(p => { const i = p.indexOf('='); o[p.slice(0, i)] = p.slice(i + 1); });
    return t(k, o);
  });
}
const loc = () => Z.sprache === 'en' ? 'en-GB' : 'de-DE';
function zahl(x, n = 0) { if (x === null || x === undefined || isNaN(x)) return '·'; return Number(x).toLocaleString(loc(), {minimumFractionDigits: n, maximumFractionDigits: n}).replace('-', '−'); }
function vz(x, n = 0) { const s = zahl(x, n); return x > 0 ? '+' + s : s; }
function proz(x, n = 0) { return zahl(x, n) + (Z.sprache === 'en' ? '%' : '\u00a0%'); }
function geld(x) {
  if (x === null || x === undefined) return '·';
  const a = Math.abs(x), en = Z.sprache === 'en';
  if (a >= 1e9) return '₪\u00a0' + zahl(x / 1e9, a >= 1e11 ? 0 : a < 1e10 ? 2 : 1).replace(/([.,]\d*?)0+$/, '$1').replace(/[.,]$/, '') + (en ? '\u00a0bn' : '\u00a0Mrd.');
  if (a >= 1e7 || a >= 1e6 && Math.round(x) % 1e5 === 0) return '₪\u00a0' + zahl(x / 1e6, Math.round(a / 1e5) % 10 ? 1 : 0) + (en ? '\u00a0m' : '\u00a0Mio.');
  return '₪\u00a0' + zahl(a >= 1e6 ? Math.round(x / 1000) * 1000 : a >= 1e4 ? Math.round(x / 100) * 100 : x);
}
function dat(iso, jahr = true, tag = false) {
  if (!iso) return '·';
  const [j, m, d] = iso.slice(0, 10).split('-').map(Number), en = Z.sprache === 'en';
  if (!m) return String(j);
  const w = tag ? TAG[Z.sprache][new Date(Date.UTC(j, m - 1, d || 1)).getUTCDay()] + ' ' : '';
  if (!d) return MON[Z.sprache][m - 1] + ' ' + j;
  return w + d + (en ? '\u00a0' : '.\u00a0') + MON[Z.sprache][m - 1] + (jahr ? ' ' + j : '');
}

/* ---------- Namen und Bilder ---------- */
const PA = p => { const k = Z.kat && Z.kat.parteien; if (!k) return {name: '?', farbe: '#5A6680'}; if (k[p]) return k[p];
  const t_ = String(p).split('+'); return t_.length > 1 && t_.every(x => k[x]) ? {name: t_.map(x => k[x].name).join(', '), farbe: k[t_[0]].farbe} : {name: '?', farbe: '#5A6680'}; };   // Fraktion aus mehreren Parteien, etwa im Stadtrat (466)
const farbeP = p => PA(p).farbe;
const nameP = p => esc(PA(p).name);
const punkt = f => `<span class="dot" style="background:${f}"></span>`;
/* Name einer Liste mit ihren Parteien, listen für Ergebnisse von früher, sonst der Stand von heute */
const aus = (L, listen) => (listen || (Z.kat && Z.kat.listen) || {})[L];
const FORM_FR = f => f === true ? '§gemeinsame Fraktion§' : f === false ? '§getrennte Fraktionen§' : '';
const plName = L => `<span data-zurliste="${esc(L)}">${punkt(farbeP(L))}${nameP(L)}</span>`;
/* teile sind die Sitze je Partei [[Partei, Sitze]], fraktion sagt, ob die Liste in der Knesset zusammenbleibt (473) */
const pl = (L, listen, teile, fraktion) => { const ps = aus(L, listen); if (!ps) return pp(L); const fr = FORM_FR(fraktion);
  return `<span class="row" style="gap:2px 8px;font-weight:inherit">${plName(L)}${chip('blau', '§Liste§')}<span class="muted" style="font-weight:400">${teile ? teile.map(([p, n]) => `<span style="white-space:nowrap">${nameP(p)} <b>${n}</b></span>`).join(', ') : ps.map(nameP).join(', ')}${fr ? `<span style="display:block">${fr}</span>` : ''}</span></span>`; };
const pp = p => p && PA(p).liste ? plName(p) : p ? `<span${Z.kat && Z.kat.parteien[p] && PA(p).name !== '?' ? ` data-zurpartei="${esc(p)}"` : ''}>${punkt(farbeP(p))}${nameP(p)}</span>` : '<span>§parteilos§</span>';
const nameM = m => esc((Z.kat && Z.kat.milieus[m]) || '?');
const nameR = r => esc((Z.kat && Z.kat.regionen[r]) || '?');
const nameRes = r => esc((Z.kat && Z.kat.ressorts[r]) || '?');
/* 495 Ein höherer Wert beim Haftalter heißt ein niedrigeres Alter (Richtung Ordnung), deshalb ist das Wort dort umgekehrt */
/* 162 Namen von Politikern und Parteien in einer Meldung führen zu ihrer Seite */
const verlinkt = t => { const k = Z.kat || {}; if (verlinkt.kat !== k) { const m = new Map();
    Object.entries(k.parteien || {}).forEach(([i, x]) => { if (x.name && x.name.length > 1 && !x.liste) m.set(x.name, `<span data-zurpartei="${esc(i)}" style="cursor:pointer;text-decoration:underline;text-decoration-color:#B4BCCB">`); });
    Object.entries(k.politiker || {}).forEach(([i, x]) => { if (x.name && x.name.includes(' ')) m.set(x.name, `<a href="#" data-go="Profil" data-p='${esc(JSON.stringify({name: i}))}' style="color:inherit">`); });
    verlinkt.kat = k; verlinkt.m = m; verlinkt.re = m.size ? new RegExp('(?<![\\p{L}\\d])(' + [...m.keys()].sort((a, b) => b.length - a.length).map(n => n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')(?![\\p{L}\\d])', 'gu') : null; }
  if (!verlinkt.re) return esc(t); let r = '', i = 0; for (const x of String(t).matchAll(verlinkt.re)) { const a = verlinkt.m.get(x[1]); r += esc(t.slice(i, x.index)) + a + esc(x[1]) + (a.startsWith('<a') ? '</a>' : '</span>'); i = x.index + x[1].length; } return r + esc(String(t).slice(i)); };
/* 156 Ja oder Nein heißt einführen oder abschaffen, bei Stufen steht der Name der neuen Stufe da */
const schrittG = (g, r) => { const x = (Z.kat && Z.kat.stufen || {})[g]; if (!x) return null; if (x[2]) return r < 0 ? '§einführen§' : '§abschaffen§'; const z = x[0][x[1] + r]; return z === undefined ? null : esc(z); };
const mehrG = (g, r) => schrittG(g, r) || ((r > 0) !== (g === 'Mindestalter für Haft') ? '§erhöhen§' : '§senken§');
const nameG = g => esc((Z.kat && Z.kat.gesetze[g]) || '?');
const textG = g => esc((Z.kat && Z.kat.gesetztexte && Z.kat.gesetztexte[g]) || '');
const POL = n => (Z.kat && Z.kat.politiker[n]) || {name: '?', bild: null};
const nameL = n => esc(POL(n).name);
const mil = nameM;
function person(n, g = 36, link = true, vor = '') {
  if (!n) return '<span>§offen§</span>';
  const a = link ? `<a data-go="Profil" data-p='${esc(JSON.stringify({name: n}))}' href="#">${nameL(n)}</a>` : nameL(n);
  return `<span class="person">${bild(POL(n).bild, g, POL(n).name)}<span>${vor}${a}</span></span>`;
}

/* ---------- Bausteine wie in den Generatoren ---------- */
const chip = (f, k) => `<span class="chip c-${f || 'grau'}">${k}</span>`;
const ch = o => !o ? '' : chip(o.f, o.k);
const z = (a, b) => `<div class="zz"><span>${a}</span>${String(b).startsWith('<') ? b : '<b>' + b + '</b>'}</div>`;
const zc = (a, o) => z(a, ch(o));
const bar = (w, f) => `<div class="bar"><span style="width:${Math.max(0, Math.min(100, w)).toFixed(1)}%${f ? ';background:' + f : ''}"></span></div>`;
const karte = (titel, inh, span = 1, extra = '') => `<section class="card${span > 1 ? ' sp' + span : ''}" ${extra}>${titel ? `<h2>${titel}</h2>` : ''}${inh}</section>`;
function tab(kopf, zeilen, me) {
  const ist = typeof me === 'function' ? me : (r, i) => i === me;
  const h = kopf && kopf.length ? '<thead><tr>' + kopf.map(x => `<th scope="col">${x}</th>`).join('') + '</tr></thead>' : '';
  return `<div class="scroll"><table class="tbl">${h}<tbody>` + zeilen.map((r, i) => `<tr${ist(r, i) ? ' class="me"' : ''}>` + r.map(c => `<td>${c}</td>`).join('') + '</tr>').join('') + '</tbody></table></div>';
}
const leer = (k = '§nichts vorhanden§') => `<span>${k}</span>`;
const los = (ziel, text, art = '', p = null) => `<a class="btn ${art}" href="#" data-go="${ziel}"${p ? ` data-p='${esc(JSON.stringify(p))}'` : ''}>${text}</a>`;
const link = (ziel, text, p = null) => `<a href="#" data-go="${ziel}"${p ? ` data-p='${esc(JSON.stringify(p))}'` : ''}>${text}</a>`;
/* Auswahl, opts Liste aus [wert, text, gesperrt]. setze schreibt den Seitenparameter und lädt die Ansicht neu */
function wahl(name, opts, an, o = {}) {
  return `<select class="${o.klasse ?? 'sel'}" name="${name}"${o.setze ? ' data-setze="1"' : ''}${o.stil ? ` style="${o.stil}"` : ''}${o.aus ? ' disabled' : ''} aria-label="${o.label || name}"${o.extra || ''}>` +
    opts.map(x => Array.isArray(x) ? x : [x, x]).map(([w, k, zu]) => `<option value="${esc(w)}"${String(w) === String(an) ? ' selected' : ''}${zu ? ' disabled' : ''}>${k}</option>`).join('') + '</select>';
}
const feld = (l, inh, quer = false) => `<label class="field${quer ? ' zeilenfeld' : ''}"><span>${l}</span>${inh}</label>`;
const fwahl = (l, name, opts, an, o = {}) => feld(l, wahl(name, opts, an, {klasse: '', ...o, label: l}), o.quer);
const eing = (l, name, wert, o = {}) => feld(l, `<input name="${name}" value="${esc(wert)}"${o.typ ? ` type="${o.typ}"` : ''}${o.min !== undefined ? ` min="${o.min}"` : ''}${o.max !== undefined ? ` max="${o.max}"` : ''}${o.stil ? ` style="${o.stil}"` : ''}>`);
/* Knopf einer Aktion. Wird nach dem Zeichnen über pruefen freigegeben oder gesperrt, Felder der umgebenden data-form gehen mit */
function akt(name, text, p = {}, o = {}) {
  return `<button type="button" class="btn ${o.art || ''}" data-akt="${name}" data-p='${esc(JSON.stringify(p))}'${o.nach ? ` data-nach="${o.nach}"` : ''}${o.frage ? ` data-frage="${o.frage}"` : ''}${o.stil ? ` style="${o.stil}"` : ''} disabled>${text}</button>`;
}
/* Antwort auf eine offene Frage des Spiels */
const antw = (id, a, text, art = '', p = {}, nach = '') => `<button type="button" class="btn ${art}" data-antwort="${esc(a)}" data-id="${esc(id)}" data-p='${esc(JSON.stringify(p))}' data-nach="${nach}">${text}</button>`;
const kopf = (titel, rechts = '', unter = '') => `<div class="head"><div><h1>${titel}</h1>${unter ? `<p>${unter}</p>` : ''}</div>${rechts ? `<div class="row">${rechts}</div>` : ''}</div>`;
const mh = (titel, rechts = '', unter = '') => `<div class="mh"><div><h1>${titel}</h1>${unter ? `<p class="muted" style="margin:4px 0 0">${unter}</p>` : ''}</div><div class="row">${rechts}</div></div>`;
const zurueck = (ziel = 'Main', k = '§Zurück ins Spiel§') => los(ziel, k, 'ghost');
const reiter = (liste, an, name) => '<div class="tabs">' + liste.map(([w, k]) => `<a href="#" class="${String(w) === String(an) ? 'on' : ''}" data-reiter="${name}" data-wert="${esc(w)}">${k}</a>`).join('') + '</div>';
const reiterSeiten = (liste, an) => '<div class="tabs">' + liste.map(([w, k]) => `<a href="#" class="${w === an ? 'on' : ''}" data-go="${w}">${k}</a>`).join('') + '</div>';
const ACHSEN = [['W', 'Wirtschaft', 'Sozialstaat', 'freier Markt'], ['R', 'Religion und Staat', 'säkular', 'religiös'], ['S', 'Sicherheit und Konflikt', 'Verhandlung', 'harte Linie'],
                ['F', 'Freiheit und Ordnung', 'liberal', 'Ordnung'], ['N', 'Nation', 'antizionistisch', 'Nationalstaat']];
const ACHSE_KURZ = {W: '§Wirtschaft§', R: '§Religion§', S: '§Sicherheit§', F: '§Freiheit§', N: '§Nation§'};
const ACHSE = {W: '§Wirtschaft§', R: '§Religion und Staat§', S: '§Sicherheit und Konflikt§', F: '§Freiheit und Ordnung§', N: '§Nation§'};
const spur = (a, w) => `<div class="spur" title="${ACHSE[a]} ${vz(w)}" aria-label="${ACHSE[a]} ${vz(w)}"><i style="left:calc(${(w + 100) / 2}% - 5px)"></i></div>`;
const ideo = pos => pos ? '<div class="leiste5">' + 'WRSFN'.split('').map(a => spur(a, pos[a])).join('') + '</div>' : '';
/* Linien, reihen [{w:[...], f:farbe}] */
function linien(reihen, h = 120, o = {}) {
  const alle = reihen.flatMap(r => r.w).filter(x => x !== null && x !== undefined);
  if (alle.length < 1) return leer('§noch kein Verlauf§');
  let lo = o.lo ?? Math.min(...alle), hi = o.hi ?? Math.max(...alle); if (hi - lo < (o.spanne ?? 1e-6)) { const m = (hi + lo) / 2, s = (o.spanne ?? 1) / 2; lo = m - s; hi = m + s; }
  const pl = r => { const n = Math.max(1, r.w.length - 1), p = r.w.map((v, i) => v == null ? null : `${(4 + i * 592 / n).toFixed(1)},${(h - 8 - (v - lo) / (hi - lo) * (h - 16)).toFixed(1)}`).filter(Boolean); if (p.length === 1) p.push('596,' + p[0].split(',')[1]);
    return `<polyline points="${p.join(' ')}" fill="none" stroke="${r.f || '#0038B8'}" stroke-width="2.5" vector-effect="non-scaling-stroke"/>`; };
  return `<svg width="100%" height="${h}" viewBox="0 0 600 ${h}" preserveAspectRatio="none" role="img" aria-label="§Verlauf§">${reihen.map(pl).join('')}<line x1="0" y1="${h - 1}" x2="600" y2="${h - 1}" stroke="#D6DEEC"/></svg>`;
}

/* ---------- Rahmen ---------- */
const NAV = [['Main', '§Übersicht§'], ['Nachrichten', '§Nachrichten§'], ['Karte', '§Karte§'], ['Kalender', '§Kalender§'], '§Eigene Partei§',
  ['Parteizentrale', '§Parteizentrale§'], ['Politiker', '§Politiker§'], ['Anwerben', '§Anwerben§'], ['Mitglieder', '§Mitglieder§'], ['Gebaeude', '§Gebäude§'], ['Finanzen', '§Finanzen§'],
  ['Wahlkampf', '§Wahlkampf§'], ['Umfragen', '§Umfragen§'], '§Land und Wähler§', ['Lage', '§Lage des Landes§'], ['Milieus', '§Milieus§'], '§Knesset und Regierung§', ['Parteien', '§Parteien§'], ['Parlament', '§Parlament§'],
  ['Politik', '§Politik§'], ['Kabinett', '§Kabinett§'], ['Ressorts', '§Ressorts§'], ['Neuwahl', '§Neuwahl und Vertrauen§'], '§Archiv§', ['Archiv', '§Statistik und Chroniken§']];
const STERN = (g, f, b) => `<svg width="${g}" height="${g}" viewBox="0 0 26 26" aria-hidden="true"><path d="M13 2 L23 19 L3 19 Z M13 24 L3 7 L23 7 Z" fill="none" stroke="${f}" stroke-width="${b}"/></svg>`;
function oben(k) {
  const zug = k.spieler_zahl > 1 ? `<span class="chip c-gelb">§Spieler {a} von {b} am Zug|a=${k.am_zug + 1}|b=${k.spieler_zahl}§</span>` : k.zuschauer ? '<span class="chip c-gelb">§Zuschauer§</span>' : '';
  const wahlt = k.wahl ? (k.wahl_wochen === 0 ? `${dat(k.wahl)}, §diese Woche§` : k.wahl_wochen <= 20 ? `${dat(k.wahl)}, §in {n} Wochen|n=${k.wahl_wochen}§` : k.vorgezogen ? dat(k.wahl) : `§regulär {d}|d=${dat(k.wahl.slice(0, 7))}§`) : '§noch kein Termin§';
  return `<header class="top"><div class="brand">${STERN(26, '#fff', 2)}Knesset Tycoon</div><div class="meta"><div><b>§Datum§</b>${dat(k.datum, true, true)}, §Woche {n}|n=${k.woche}§</div><div><b>§Knessetwahl§</b>${wahlt}</div>` +
    (k.partei ? `<div><b>§Konto {p}|p=${nameP(k.partei)}§</b>${geld(k.konto)}</div>` : '') + `</div><div class="spacer"></div>${zug}<button class="btn white" type="button" data-hilfe aria-label="§Hilfe§" title="§Hilfe§" style="font-weight:800">?</button>${los('Menue', '§Menü§', 'white')}<button class="btn white" type="button" data-wochen="1" ${k.spieler_zahl > 1 ? 'hidden' : ''}>§Mehrere Wochen§</button><button class="btn white" type="button" data-woche="1">${k.spieler_zahl > 1 && !k.letzter ? '§Zug beenden§' : '§Woche beenden§'}</button></header>`;
}
/* Diese Bildschirme zeigen ihre Frage selbst, überall sonst füllt sie den Ereignisbildschirm oder steht als Karte oben */
const EIGENE_FRAGE = ['Zustimmung', 'Bestaetigung'];
function rahmen(s, d) {
  const f = d.frage_ && !EIGENE_FRAGE.includes(s.name) ? d.frage_ : null;
  const inh = s.art === 'ereignis' && f ? frageSeite(f, d) : (f && s.art !== 'frei' ? frageKasten(f, d) : '') + s.html(d);
  if (s.art === 'frei') return inh;
  const k = d.kopf;
  if (s.art === 'ereignis') return `<div class="kt">${oben(k)}<div class="dim"><div class="modal" role="dialog">${inh}</div></div></div>`;
  const nav = NAV.map(n => typeof n === 'string' ? `<div class="grp">${n}</div>` : `<a href="#" data-go="${n[0]}"${n[0] === (d.fremd ? 'Parteien' : s.nav) ? ' class="on"' : ''}>${n[1]}</a>`).join('');
  return `<div class="kt">${oben(k)}<div class="body"><nav class="nav" aria-label="§Bereiche§">${nav}</nav><main class="main">${(Z.stapel || []).length ? '<button class="btn ghost" type="button" data-zurueckseite style="align-self:flex-start;min-height:32px;padding:0 12px">§Zurück zur vorigen Seite§</button>' : ''}${inh}</main></div></div>`;
}
const frei = (inh, breite = 1200, streif = true) => `<div class="frei">${streif ? '<div class="streif"></div>' : ''}<div class="innen" style="max-width:${breite}px">${inh}</div></div>`;

/* ---------- Seitenwechsel ---------- */
const wurzel = () => document.getElementById('app');
let lauf = 0;
async function zeige(name, param = {}, o = {}) {
  if (!S[name]) { console.error('Seite fehlt ' + name); return; }
  const nr = ++lauf; let d;
  try { d = await py('ansicht', name, param); }
  catch (e) { console.error(String(e)); melde('§Diese Seite lässt sich gerade nicht öffnen§', true); return; }
  if (nr !== lauf) return;
  if (d && d.umleiten) return zeige(d.umleiten, d.param || (param.frage ? {frage: param.frage} : {}), o);
  if (name.startsWith('Parteizentrale') && Z.d && !Z.seite.startsWith('Parteizentrale') && Z.seite !== 'Profil') Z.woherP = {seite: Z.seite, param: Z.param};
  if (name === 'Profil' && Z.seite !== 'Profil' && Z.d) Z.woher = {seite: Z.seite, param: Z.param};   // für den Knopf Zurück im Profil
  const alt = document.querySelector('.main,.dim,.frei'), oben_ = o.bleibt && alt ? alt.scrollTop : o.oben || 0;
  if (!o.bleibt && !o.zurueck && Z.d && Z.seite && Z.seite !== name && S[Z.seite].art !== 'ereignis') { (Z.stapel = Z.stapel || []).push({seite: Z.seite, param: Z.param, oben: alt ? alt.scrollTop : 0}); if (Z.stapel.length > 30) Z.stapel.shift(); }   // 72
  if (S[name].art === 'frei') Z.stapel = [];
  Z.seite = name; Z.param = param; Z.d = d;
  if (d.katalog) Z.kat = d.katalog;
  let html; try { html = rahmen(S[name], d); } catch (e) { console.error(name + ' ' + e.stack); return; }
  wurzel().innerHTML = tt(html);
  document.documentElement.lang = Z.sprache; document.title = 'Knesset Tycoon';
  const neu = document.querySelector('.main,.dim,.frei'); if (neu) neu.scrollTop = oben_;
  const fr = d.frage_ && !EIGENE_FRAGE.includes(name) && S[name].art !== 'frei' ? d.frage_ : null;
  merkSetzen(wurzel());
  if (S[name].nach && !(fr && S[name].art === 'ereignis')) S[name].nach(wurzel(), d);
  if (fr) { const x = fragenTeile(fr, d); if (x.nach) x.nach(wurzel()); paketZaehlen(wurzel()); }
  wechselZeigen(d.kopf);
  listen(wurzel()); verlinke(wurzel()); kuerzen(wurzel()); klickZeilen(wurzel()); tutorialNach(name, d); await pruefeAlle(); document.body.dataset.fertig = name; 
}
/* 72 Zurück zur Seite davor, an dieselbe Stelle, auch mit der Zurück-Taste der Maus */
function zurueckSeite() { const x = (Z.stapel || []).pop(); if (x) zeige(x.seite, x.param, {zurueck: true, oben: x.oben}); }
document.addEventListener('click', e => { if (e.target.closest('[data-zurueckseite]')) { e.preventDefault(); zurueckSeite(); } });
document.addEventListener('mouseup', e => { if (e.button === 3) { e.preventDefault(); if (Z.d && S[Z.seite].art !== 'ereignis') zurueckSeite(); } });
const neu = (p = {}) => zeige(Z.seite, {...Z.param, ...p}, {bleibt: true});
function teil(el, html) { el.innerHTML = tt(html); listen(el); verlinke(el); klickZeilen(el); }
/* Jeder Parteiname im Text lässt sich anklicken, auch mitten im Satz. Namen von Politikern bleiben, wie sie sind */
function verlinke(el) {
  if (!Z.d || !Z.d.kopf || !Z.kat || S[Z.seite].art === 'frei') return;
  if (Z.namenKat !== Z.kat) { Z.namenKat = Z.kat; const n = {}; Object.entries(Z.kat.parteien).forEach(([k, x]) => { if (x.name && x.name !== '?' && x.name.length > 1 && (!n[x.name] || !x.liste === !Z.kat.parteien[n[x.name]].liste && k.length > n[x.name].length || !x.liste && Z.kat.parteien[n[x.name]].liste)) n[x.name] = k; });
    const w = Object.keys(n), pol = Object.values(Z.kat.politiker).map(x => x.name).filter(x => x && w.some(y => x.split(/[ -]/).includes(y))), um = x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    Z.namen = n; Z.namenRe = w.length ? new RegExp(`(?<![\\p{L}\\p{N}'’-])(${[...pol, ...w].sort((a, b) => b.length - a.length).map(um).join('|')})(?![\\p{L}\\p{N}'’-])`, 'gu') : null; }
  if (!Z.namenRe) return;
  const g = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), alle = [];
  while (g.nextNode()) { const x = g.currentNode; if (x.data.trim().length > 1 && !x.parentElement.closest('a,button,select,textarea,svg,script,style,.person,[data-zurpartei],[data-zurliste],[data-tour]')) alle.push(x); }
  alle.forEach(x => { const s = x.data; let i = 0, f = null; for (const m of s.matchAll(Z.namenRe)) { const k = Z.namen[m[0]]; if (!k) continue; f = f || document.createDocumentFragment(); f.append(s.slice(i, m.index)); const e = document.createElement('span'); e.dataset.zurpartei = k; e.textContent = m[0]; f.append(e); i = m.index + m[0].length; } if (f) { f.append(s.slice(i)); x.replaceWith(f); } });
}
/* Fenster einer gemeinsamen Liste mit ihren Parteien (474) */
async function listenFenster(L) {
  const d = await py('ansicht', 'Liste', {liste: L}); if (!d || !d.liste) return; if (d.katalog) Z.kat = d.katalog;
  fensterAuf(`<div class="mh"><div class="row">${logo(L, 48)}<div><h1>${nameP(L)}</h1><span class="muted">§Gemeinsame Liste§</span></div></div><div class="row">${d.heute ? chip(d.fraktion ? 'blau' : 'grau', FORM_FR(d.fraktion)) : chip('grau', '§gibt es nicht mehr§')}</div></div><div class="mb">${tab(['§Partei§', '§Vorsitz§', '§Sitze jetzt§', ...(d.umfrage === null ? [] : ['§Umfrage§'])], [...d.parteien.map(x => [pp(x.partei), x.chef ? person(x.chef, 30, false) : '', x.sitze, ...(d.umfrage === null ? [] : [x.umfrage])]), ['<b>§zusammen§</b>', '', `<b>${d.sitze}</b>`, ...(d.umfrage === null ? [] : [`<b>${d.umfrage}</b>`])]])}</div>`);
}
function fensterAuf(inh) {
  document.querySelectorAll('.pfenster:not(.fragefenster)').forEach(x => x.remove());
  const w = document.createElement('div'); w.className = 'warten voll pfenster'; w.innerHTML = tt(`<div class="modal" role="dialog">${inh}<div class="mf"><button class="btn" type="button" data-schluss>§Schließen§</button></div></div>`);
  const zu = () => { w.remove(); document.removeEventListener('keydown', taste, true); }, taste = e => { if (e.key === 'Escape') { e.stopPropagation(); zu(); } };
  document.body.append(w); w.addEventListener('click', e => { if (e.target === w || e.target.closest('[data-schluss]')) zu(); }); document.addEventListener('keydown', taste, true); w.querySelector('[data-schluss]').focus({preventScroll: true}); return w;
}
/* In Verhandlungen und Ereignissen öffnet sich die Partei darüber, damit Eingaben darunter erhalten bleiben */
async function parteiFenster(p) {
  let d = await py('ansicht', 'Parteizentrale', {partei: p}); if (d && d.umleiten) { if (d.umleiten === 'Parteien') return; d = await py('ansicht', d.umleiten, d.param || {partei: p}); } if (!d || d.umleiten || !d.partei) return;
  const w = fensterAuf(parteiInhalt(d));
  w.querySelectorAll('a[data-go="Parteizentrale"]').forEach(x => { const s = document.createElement('span'); s.dataset.zurpartei = JSON.parse(x.dataset.p || '{}').partei; s.innerHTML = x.innerHTML; x.replaceWith(s); });
  w.querySelectorAll('a[data-go]').forEach(x => { const s = document.createElement('span'); s.innerHTML = x.innerHTML; x.replaceWith(s); });
}
/* Offene Entscheidungen kommen als Fenster, neue nach der Woche, alle noch einmal vor dem Ablauf ihrer Frist (475) */
Z.gesehen = new Set();
async function fragenFenster(liste, letzte = false) {
  for (const f0 of liste) {
    if (!(await py('fragen') || []).some(x => x.id === f0.id)) continue; Z.gesehen.add(f0.id);
    let d = await py('ansicht', f0.bildschirm, {frage: f0.id}); for (let i = 0; d && d.umleiten && i < 3; i++) d = await py('ansicht', d.umleiten, {...(d.param || {}), frage: f0.id});
    const f = d && d.frage_ && d.frage_.id === f0.id ? d.frage_ : null; if (!f) { await zeige('Nachrichten', {reiter: 'fragen'}); return false; }
    if (d.katalog) Z.kat = d.katalog;
    const weiter = await new Promise(fertig => {
      const w = document.createElement('div'), std = f.art !== 'abstimmung' && f.standard && Z.texte['antwort_' + f.standard] !== undefined ? '§antwort_' + f.standard + '§' : null, x = fragenTeile(f, d); w.className = 'warten voll pfenster fragefenster';
      w.innerHTML = tt(`<div class="modal" role="dialog">${frageSeite(f, d)}</div>`); document.body.append(w);
      const fuss = w.querySelector('.mf'), sp = fuss.querySelector('a[data-go="Nachrichten"]'); if (sp) sp.remove();
      const h = document.createElement('div'); h.className = 'row'; h.style.marginRight = 'auto'; h.innerHTML = tt(`<button class="btn ghost" type="button" data-spaeter>${letzte ? '§Ohne Antwort weiter§' : '§Später§'}</button><span class="muted">${letzte ? '§Letzte Gelegenheit, die Frist endet diese Woche.§' : f.bis ? `§Zeit bis {d}|d=${dat(f.bis)}§` : ''}${std ? ` §Ohne Antwort gilt§ <b>${std}</b>` : ''}</span>`); fuss.prepend(h);
      listen(w); verlinke(w); if (x.nach) x.nach(w); paketZaehlen(w); klickZeilen(w); pruefeAlle(w);
      w.fertig = v => { w.remove(); fertig(v); }; w.querySelector('[data-spaeter]').onclick = () => w.fertig('spaeter');
    });
    if (weiter === 'weg') return false;
  }
  const n = letzte ? [] : await neueFragen(); if (n.length) return fragenFenster(n);   // eine Antwort kann die nächste Frage nach sich ziehen
  return true;
}
const neueFragen = async () => (await py('fragen') || []).filter(f => !f.pflicht && !String(f.id).startsWith('j') && !Z.gesehen.has(f.id));

/* ---------- Aktionen ---------- */
function werte(el) {
  const p = JSON.parse(el.dataset.p || '{}'), f = el.closest('[data-form]') || (el.dataset.sammeln && document.querySelector('[data-frage-inh] [data-form]'));
  if (f) f.querySelectorAll('[name]').forEach(x => {
    if (x.dataset.setze || x.disabled || x.closest('[data-form]') !== f) return;   // 478 ein Formular im Formular (Agentur unter der Buchung) zählt nur für sich
    if (x.type === 'checkbox') { if (x.dataset.liste) { (p[x.name] = p[x.name] || []); if (x.checked) p[x.name].push(x.value); } else p[x.name] = x.checked; }
    else if (x.type === 'number' || x.type === 'range' || x.dataset.zahl) p[x.name] = (x.dataset.zahl ? Number(String(x.value).replace(/[^\d]/g, '')) : Number(x.value));
    else p[x.name] = x.value === '' ? null : x.value;
  });
  return el.dataset.sammeln ? SAMMLER[el.dataset.sammeln](p) : p;
}
const FARBEN = {gruen: '§gute Chance§', gelb: '§vielleicht§', orange: '§eher nicht§', rot: '§kaum§', schwarz: '§ausgeschlossen§'};
async function pruefeAlle(w = wurzel()) {
  const ks = [...w.querySelectorAll('[data-akt]')]; if (!ks.length) return;
  let r; try { r = await py('pruefen_liste', ks.map(k => [k.dataset.akt, werte(k)])); } catch (e) { console.error(String(e)); return; }
  ks.forEach((k, i) => {
    const x = r[i] || {ok: false, grund: 'noch_nicht_gebaut'};
    k.disabled = !x.ok; k.title = x.ok ? '' : tt(grund(x.grund));
    const f = k.closest('[data-form]'); if (!f) return;
    const pr = f.querySelector('[data-zeige=preis]'), fa = f.querySelector('[data-zeige=farbe]'), gr = f.querySelector('[data-zeige=grund]');
    if (pr && x.preis !== undefined && x.preis !== null) teil(pr, geld(x.preis));
    if (fa && x.farbe) teil(fa, chip(x.farbe, FARBEN[x.farbe] || ''));
    if (gr) teil(gr, x.ok ? '' : x.grund === 'kein_geld' && x.folgen && x.folgen.fehlt ? `§Es fehlen {n}. Bezahlt wird beim Buchen, einen Kredit gibt es unter Finanzen.|n=${geld(x.folgen.fehlt)}§` : grund(x.grund));
  });
}
function grund(g) { const k = 'grund_' + (g || 'unbekannt'); return Z.texte[k] !== undefined ? '§' + k + '§' : (console.warn('Grund ohne Text ' + g), '§grund_unbekannt§'); }
function melde(k, rot) {
  document.querySelectorAll('.meldefeld').forEach(x => x.remove());
  const d = document.createElement('div'); d.className = 'meldefeld' + (rot ? ' rot' : ''); d.setAttribute('role', 'status'); d.innerHTML = tt(k); document.body.append(d); setTimeout(() => d.remove(), 3500);
}
async function warte(fn, k = '§Einen Moment§') {
  const w = document.createElement('div'); w.className = 'warten'; w.innerHTML = '<span>' + tt(k) + '</span>'; document.body.append(w);
  try { return await fn(); } catch (e) { console.error(String(e)); melde('§Das hat nicht geklappt§', true); return null; } finally { w.remove(); }
}
function frageJa(k) {
  return new Promise(ja => {
    const w = document.createElement('div'); w.className = 'warten'; w.innerHTML = tt(`<div class="modal" style="max-width:460px"><div class="mb"><b>${k}</b></div><div class="mf"><button class="btn ghost" data-n>§Abbrechen§</button><button class="btn" data-j>§Ja§</button></div></div>`);
    document.body.append(w); w.onclick = e => { if (e.target.dataset.j !== undefined) { w.remove(); ja(true); } if (e.target.dataset.n !== undefined) { w.remove(); ja(false); } };
  });
}
/* Der Wahlkampf beginnt, eigenes Fenster mit dem Weg dorthin (465) */
function wahlkampfStart(x) { if (!x) return; const st = x.art === 'kommunal', w = document.createElement('div'); w.className = 'warten voll pfenster';
  w.innerHTML = tt(`<div class="modal" role="dialog" style="max-width:520px"><div class="mb"><h1>${st ? '§Der Wahlkampf in den Städten beginnt§' : '§Der Wahlkampf zur Knesset beginnt§'}</h1><span>§Gewählt wird am {d}. Ab jetzt kannst du werben.|d=${dat(x.tag)}§</span>${x.getrennt ? `<span><b>§Eure Liste tritt ohne gemeinsame Fraktion an. Am Tag nach der Wahl löst sie sich auf, und jede Partei hat nur ihre eigenen Sitze.§</b></span>` : ''}</div><div class="mf"><button class="btn ghost" type="button" data-schluss>§Schließen§</button><button class="btn" type="button" data-hin>§Zum Wahlkampf§</button></div></div>`);
  document.body.append(w); w.addEventListener('click', e => { if (e.target === w || e.target.closest('[data-schluss]')) w.remove(); else if (e.target.closest('[data-hin]')) { w.remove(); zeige(st ? 'WahlkampfKommunal' : 'Wahlkampf'); } }); w.querySelector('[data-hin]').focus(); }
/* Sturz, Wechsel der Regierung und Neuwahl als eigenes Fenster */
const warteschlange = [];
function regierungFenster(x, titel = '§Regierung§') { if (!x || !x.length) return;
  if (document.querySelector('[data-meldefenster]')) { warteschlange.push([x, titel]); return; }   // nacheinander, nicht übereinander
  const w = document.createElement('div'); w.className = 'warten voll pfenster'; w.dataset.meldefenster = '1';
  w.innerHTML = tt(`<div class="modal" role="dialog" style="max-width:560px"><div class="mb"><h1>${titel}</h1>${x.map(t => `<span>${esc(t)}</span>`).join('')}</div><div class="mf"><button class="btn" type="button" data-schluss>§Weiter§</button></div></div>`);
  document.body.append(w); w.addEventListener('click', e => { if (e.target === w || e.target.closest('[data-schluss]')) { w.remove(); const n = warteschlange.shift(); if (n) regierungFenster(...n); } }); w.querySelector('[data-schluss]').focus(); }
async function woche() {
  if (!await fragenFenster(await py('fristen') || [], true)) return;
  const r = await warte(() => py('zug_beenden'), '§Die Woche läuft§'); if (!r) return;
  await wocheZeigen(r); if (r.woche_gerechnet && !r.bildschirm && !r.grund) { const n = await neueFragen(); if (n.length && await fragenFenster(n)) await neu(); } wahlkampfStart(r.wahlkampf); regierungFenster(r.regierung); regierungFenster(r.eigenes, '§Das betrifft deine Partei§');
}
async function wocheZeigen(r) {
  if (r.grund && !r.bildschirm) { melde(grund(r.grund), true); if (r.grund === 'frage_offen') return zeige('Nachrichten', {reiter: 'fragen'}); return; }
  if (r.grund) melde(grund(r.grund), true);
  if (r.bildschirm) return zeige(r.bildschirm, r.param || {});
  if (S[Z.seite].art === 'ereignis') return zeige('Main');
  return zeige(Z.seite, Z.param, {bleibt: true});
}
/* Mehrere Wochen am Stück. Hält an, sobald eine Frage kommt, gewählt wird oder sich an der Regierung etwas tut (463) */
/* 73 Aussetzen bei mehreren Spielern, solange noch ein anderer spielt */
const aussetzTeil = () => { const k = Z.d && Z.d.kopf; if (!k || !(k.spieler_zahl > 1)) return ''; const pa = k.pausen || [];
  return `${pa.map(x => `<div class="zz"><span>§{p} setzt aus bis {d}|p=${nameP(x.partei)}|d=${dat(x.bis)}§</span><button class="btn ghost" type="button" data-pauseende="${x.nr}">§Beenden§</button></div>`).join('')}${pa.length < k.spieler_zahl - 1 ? `<h2>§Aussetzen§</h2><span>§Die anderen spielen allein weiter. Du bist wieder dran, wenn die Zeit um ist oder dich etwas fragt. Bei Abstimmungen stimmt so lange der Computer für dich.§</span><div class="row" style="flex-wrap:wrap">${[4, 12, 26, 52].map(n => `<button class="btn ghost" type="button" data-pause="${n}">§{n} Wochen|n=${n}§</button>`).join('')}</div>` : ''}`; };
function wochenWahl() {
  const w = document.createElement('div'); w.className = 'warten voll pfenster'; w.innerHTML = tt(`<div class="modal" role="dialog" style="max-width:560px"><div class="mb"><h1>§Mehrere Wochen am Stück§</h1><span>§Das Spiel hält an, sobald du gefragt wirst, gewählt wird, der Wahlkampf beginnt oder die Regierung wechselt.§</span><div class="row" style="flex-wrap:wrap">${[4, 12, 26, 52].map(n => `<button class="btn" type="button" data-n="${n}">§{n} Wochen|n=${n}§</button>`).join('')}</div><label class="row" style="gap:8px"><input type="checkbox" data-auto${Z.auto ? ' checked' : ''}> §Bei Abstimmungen stimmt der Computer für mich§</label>${aussetzTeil()}</div><div class="mf"><button class="btn ghost" type="button" data-schluss>§Abbrechen§</button></div></div>`);
  const zu = () => { w.remove(); document.removeEventListener('keydown', taste, true); }, taste = e => { if (e.key === 'Escape') { e.stopPropagation(); zu(); } };
  document.body.append(w); document.addEventListener('keydown', taste, true); w.querySelector('[data-n]').focus();
  w.addEventListener('click', e => { if (e.target === w || e.target.closest('[data-schluss]')) return zu(); const pe = e.target.closest('[data-pauseende]'), pn = e.target.closest('[data-pause]');
    if (pe) { zu(); py('aussetzen_ende', +pe.dataset.pauseende).then(() => neu()); return; } if (pn) { zu(); warte(() => py('aussetzen', +pn.dataset.pause), '§Die Woche läuft§').then(r => r && wocheZeigen(r)); return; }
    const b = e.target.closest('[data-n]'); if (b) { Z.auto = w.querySelector('[data-auto]').checked; zu(); wochen(+b.dataset.n); } });
}
async function wochen(n) {
  const w = document.createElement('div'); w.className = 'warten voll'; w.innerHTML = tt(`<div class="modal" role="status" style="max-width:460px"><div class="mb"><b data-stand></b><div style="background:#EEF2F8;border-radius:8px;height:12px"><div data-fort style="height:12px;border-radius:8px;background:#0038B8;width:0"></div></div></div><div class="mf"><button class="btn ghost" type="button" data-halt>§Anhalten§</button></div></div>`);
  if (!await fragenFenster(await py('fristen') || [], true)) return;
  if (Z.auto) await py('stimme_auto', true);
  let halt = false, i = 0, r = null, fr = []; w.querySelector('[data-halt]').onclick = () => { halt = true; }; document.body.append(w);
  try {
    (await py('fragen') || []).forEach(f => Z.gesehen.add(f.id));
    while (i < n && !halt) {
      if (i && (await py('fristen') || []).length) { fr = await py('fristen'); fr.letzte = true; break; }
      teil(w.querySelector('[data-stand]'), `§Woche {a} von {b}|a=${i + 1}|b=${n}§`); r = await py('zug_beenden'); if (!r || r.grund) break;
      if (r.woche_gerechnet) i++; w.querySelector('[data-fort]').style.width = 100 * i / n + '%';
      if (r.bildschirm || r.halt || !r.woche_gerechnet) break;
      fr = await neueFragen(); if (fr.length) break;
    }
  } catch (e) { console.error(String(e)); r = null; } finally { w.remove(); if (Z.auto) await py('stimme_auto', false); }
  if (!r) { if (!i && halt) return; melde('§Das hat nicht geklappt§', true); return zeige('Main'); }
  if (r.grund) { melde(grund(r.grund), true); return zeige(r.bildschirm || 'Nachrichten', r.param || (r.grund === 'frage_offen' ? {reiter: 'fragen'} : {})); }
  await zeige(r.bildschirm || 'Nachrichten', r.param || {}); if (i) melde(i === 1 ? '§Eine Woche ist vergangen§' : `§{n} Wochen sind vergangen|n=${i}§`); if (fr.length && await fragenFenster(fr, !!fr.letzte)) await neu(); wahlkampfStart(r.wahlkampf); regierungFenster(r.regierung); regierungFenster(r.eigenes, '§Das betrifft deine Partei§');
}
/* Der Name einer Partei führt in Listen und Karten zu ihrer Seite */
const listenLink = e => Z.d && Z.d.kopf && S[Z.seite].art !== 'frei' && !e.target.closest('a,button,input,select') ? e.target.closest('[data-zurliste]') : null;
const parteiLink = e => Z.d && Z.d.kopf && S[Z.seite].art !== 'frei' && !e.target.closest('a,button,input,select') ? e.target.closest('[data-zurpartei]') : null;
/* Politiker lassen sich auch über ihr Bild öffnen, in Listen mit dem Namen vorn über die ganze Zeile */
const profilLink = e => { if (e.target.closest('[data-zurpartei]')) return null; const x = e.target.closest('.person') || !e.target.closest('a,button,input,select,label') && e.target.closest('tr.zeile'); return x && x.querySelector('a[data-go="Profil"]'); };
/* Führt eine Zeile an genau einen Ort, reicht ein Klick irgendwo darauf (467) */
function zeilenZiel(x) {
  if (x.querySelector('input,select,textarea,[data-akt],[data-antwort],[data-jn]')) return null;
  const z_ = x.querySelectorAll('a[data-go]:not([data-go=""]):not([data-go="Profil"]),a[data-region],button[data-opt]:not([disabled]),button[data-wer]:not([disabled])'); return z_.length === 1 ? z_[0] : null;
}
/* 125 Lange Tabellen zeigen erst die ersten 15 Zeilen, der Rest kommt auf Knopfdruck. Die eigene Zeile bleibt immer sichtbar */
const kuerzen = w => w.querySelectorAll('.tbl').forEach(x => { const n = x.tBodies[0] ? x.tBodies[0].rows.length : 0; if (n < 21 || x.closest('.modal') || x.querySelector('tbody input,tbody select')) return;
  const k = Z.seite + '|' + [...document.querySelectorAll('.tbl')].indexOf(x); if (KURZ_AUF.has(k)) return; x.classList.add('kurz'); const b = document.createElement('button'); b.type = 'button'; b.className = 'btn ghost'; b.style.alignSelf = 'flex-start'; b.innerHTML = tt(`§Alle {n} zeigen|n=${n}§`);
  b.onclick = () => { KURZ_AUF.add(k); x.classList.remove('kurz'); b.remove(); }; (x.closest('.scroll') || x).after(b); });
const KURZ_AUF = new Set();
const klickZeilen = w => w.querySelectorAll('.tbl tbody tr:not(.zeile),.zz').forEach(x => { if (zeilenZiel(x)) x.classList.add('klick'); });
document.addEventListener('click', e => { if (e.target.closest('a,button,input,select,textarea,label,summary,th') || profilLink(e) || parteiLink(e) || listenLink(e)) return; const x = e.target.closest('.klick'), l = x && zeilenZiel(x); if (l) l.click(); });
document.addEventListener('click', async e => {
  const a = e.target.closest('a[href="#"],[data-go],[data-akt],[data-woche],[data-wochen],[data-antwort],[data-reiter],[data-hilfe]') || profilLink(e) || parteiLink(e) || listenLink(e); if (!a) return;
  if (a.dataset.zurliste) { e.preventDefault(); return listenFenster(a.dataset.zurliste); }
  if (a.dataset.hilfe !== undefined) return hilfeZeigen();
  if (a.dataset.zurpartei) e.preventDefault();   // im Kästchen mit Häkchen öffnet der Name die Partei, angekreuzt wird daneben
  if (a.dataset.zurpartei) return S[Z.seite].art === 'spiel' && !a.closest('.pfenster') ? zeige('Parteizentrale', {partei: a.dataset.zurpartei}) : parteiFenster(a.dataset.zurpartei);
  if (a.tagName === 'A') e.preventDefault();
  if (a.disabled) return;
  if (a.dataset.go) return zeige(a.dataset.go, JSON.parse(a.dataset.p || '{}'));
  if (a.dataset.reiter) return neu({[a.dataset.reiter]: a.dataset.wert});
  if (a.dataset.woche) return woche();
  if (a.dataset.wochen) return wochenWahl();
  if (a.dataset.akt) {
    const p = werte(a); if (a.dataset.frage && !await frageJa(a.dataset.frage)) return;
    const r = await warte(() => py('ausfuehren', a.dataset.akt, p)); if (!r) return;
    if (r.bildschirm) return zeige(r.bildschirm, r.param || {});
    if (!r.ok) return melde(grund(r.grund), true);
    melde(antwortMeldung(r.ergebnis));
    if (a.dataset.akt === 'buendnis_anbieten' && r.ergebnis && r.ergebnis.antwort === 'ja') await zeige('Parteizentrale'); else await (a.dataset.nach ? zeige(a.dataset.nach) : neu());   // 131 die andere Partei gibt es nicht mehr
    const n = await neueFragen(); if (n.length && await fragenFenster(n)) await neu(); return;   // was daraus folgt, wird gleich gefragt
  }
  if (a.dataset.antwort) {
    const r = await warte(() => py('antworten', a.dataset.id, a.dataset.antwort, werte(a))); if (!r) return;
    if (r.ok === false) return melde(grund(r.grund), true);
    const ff = a.closest('.fragefenster'); if (ff) { if (r.bildschirm) { ff.fertig('weg'); return zeige(r.bildschirm, r.param || {}); } melde(antwortMeldung(r.ergebnis)); return ff.fertig('ja'); }
    if (r.zug && r.zug.wahlkampf) setTimeout(() => wahlkampfStart(r.zug.wahlkampf), 600);
    if (r.zug && r.zug.regierung) setTimeout(() => regierungFenster(r.zug.regierung), 600);
    if (r.zug && r.zug.eigenes) setTimeout(() => regierungFenster(r.zug.eigenes, '§Das betrifft deine Partei§'), 600);
    if (r.bildschirm) return zeige(r.bildschirm, r.param || {});
    melde(antwortMeldung(r.ergebnis));
    if (r.zug && r.zug.woche_gerechnet) { await zeige(a.dataset.nach || 'Main'); const n = await neueFragen(); if (n.length && await fragenFenster(n)) await neu(); return; }   // 494 auch nach einer Woche, die eine Frage unterbrochen hat
    if (a.dataset.danach) { const fr = (await py('fragen') || []).find(x => x.art === a.dataset.danach); if (fr) return zeige(fr.bildschirm, {frage: fr.id}); }
    return zeige(a.dataset.nach || (r.zug ? 'Main' : 'Nachrichten'));
  }
});
const antwortMeldung = e => { if (e && e.erfolg === false) return '§Der Versuch ist gescheitert§'; if (e && e.erfolg) return '§Das hat geklappt§'; const k = e && e.antwort && 'ergebnis_' + e.antwort; return k && Z.texte[k] !== undefined ? '§' + k + '§' : '§Erledigt§'; };
/* Mehrere Spieler an einem Rechner. Beim Wechsel bleibt der Bildschirm verdeckt, bis der Nächste übernimmt */
function wechselZeigen(k) {
  if (!k) { Z.amZug = null; return; }
  const alt = Z.amZug; Z.amZug = k.spieler_zahl > 1 ? k.am_zug : null;
  if (Z.amZug === null || alt === null || alt === undefined || alt === Z.amZug) return;
  const w = document.createElement('div'); w.className = 'warten voll';
  w.innerHTML = tt(`<div class="modal" style="max-width:460px"><div class="mb"><h1>§Spieler {n} ist am Zug|n=${k.am_zug + 1}§</h1>${k.partei ? pp(k.partei) : ''}</div><div class="mf"><button class="btn" type="button">§Weiter§</button></div></div>`);
  document.body.append(w); w.querySelector('button').onclick = () => w.remove(); w.querySelector('button').focus();
}
/* Formulare mit data-merk behalten ihre Auswahl nach dem Buchen und beim Wiederkommen. Gibt es die Dauer nicht mehr, gilt die längste */
const MERK = {};
function merkSetzen(w) { w.querySelectorAll('[data-merk] select[name]').forEach(x => { const f = x.closest('[data-merk]'), v = (MERK[f.dataset.merk] || {})[x.name]; if (v === undefined) return;
  if ([...x.options].some(o => o.value === v)) x.value = v; else if (x.name === 'wochen' && x.options.length) x.selectedIndex = x.options.length - 1; }); }
let bremse;
document.addEventListener('change', e => {
  const x = e.target; if (!x.name) return;
  const mk = x.closest('[data-merk]'); if (mk) (MERK[mk.dataset.merk] ||= {})[x.name] = x.value;
  if (x.dataset.setze) return neu({[x.name]: x.type === 'checkbox' ? x.checked : x.value});
  if (x.closest('[data-form]')) { clearTimeout(bremse); bremse = setTimeout(() => pruefeAlle(x.closest('[data-form]')), 120); }
});
async function sprache(sp) { Z.texte = await py('texte', sp); Z.sprache = sp; }
async function los_gehts() {
  const st = await py('start'); await sprache(st.sprache);
  const u = new URLSearchParams(location.search);
  if (u.get('sprache')) { await py('sprache_setzen', u.get('sprache')); await sprache(u.get('sprache')); }
  await zeige(u.get('seite') || 'Menue', JSON.parse(u.get('param') || '{}'));
}
if (!location.search.includes('fenster=1')) window.addEventListener('load', () => { setInterval(() => { if (!Z.ende) py('lebt').catch(() => {}); }, 20000); if (!Z.gestartet) { Z.gestartet = true; los_gehts(); } });
window.addEventListener('pywebviewready', () => { if (!Z.gestartet) { Z.gestartet = true; los_gehts(); } });
