/* Listen sortieren und eingrenzen. Gilt für jede Tabelle mit Kopfzeile, die Seiten selbst müssen dafür nichts tun.
Klick auf eine Spalte sortiert, der zweite Klick dreht um, der dritte stellt die alte Reihenfolge her. Ab 15 Zeilen kommen Auswahlfelder dazu.
Der Stand bleibt je Seite gemerkt, solange das Programm läuft. */
'use strict';
const OHNE = '-', LISTEN = {}, FILTER = ['Partei', 'Typ', 'Bereich', 'Aussicht', 'Milieu', 'Heimat', 'Amt', 'Stadt', 'möglicher Partner', 'Beziehung'];
const CHIPRANG = ['c-gruen', 'c-blau', 'c-gelb', 'c-orange', 'c-rot', 'c-schwarz', 'c-grau'];
const zellText = c => c.textContent.replace(/\u00a0/g, ' ').trim();
/* Datum im Text als Zahl. Ohne Jahr gilt der letzte solche Tag vor dem Datum im Spiel */
function datumWert(x) {
  if (x === t('heute')) return 99999999;
  const m = x.match(/^(?:(\d{1,2})\.? )?([^\d\s.]+)\.?(?: (\d{4}))?(?: \d{1,2}:\d{2})?$/); if (!m) return /^(1[89]|20)\d\d$/.test(x) ? +x * 10000 : null;
  const mo = MON[Z.sprache].indexOf(m[2]) + 1; if (!mo || !m[1] && !m[3]) return null;
  const tag = mo * 100 + +(m[1] || 0), jetzt = (Z.d && Z.d.kopf && Z.d.kopf.datum || '2015-01-01').split('-').map(Number);
  return +(m[3] || (tag > jetzt[1] * 100 + jetzt[2] ? jetzt[0] - 1 : jetzt[0])) * 10000 + tag;
}
/* Zahl am Anfang des Texts, auch mit Vorzeichen, Schekel, Prozent, Mio. und Mrd. */
function zahlWert(x) {
  const m = x.replace('\u2212', '-').match(/^(?:₪ ?)?([+-]?)(?:₪ ?)?(\d[\d.,]*)(?: ?(Mio|Mrd|m\b|bn\b))?/); if (!m) return null;
  const roh = m[2].replace(/[.,]$/, ''), n = Number(Z.sprache === 'en' ? roh.replace(/,/g, '') : roh.replace(/\./g, '').replace(',', '.'));
  return isNaN(n) ? null : (m[1] === '-' ? -n : n) * ({Mio: 1e6, m: 1e6, Mrd: 1e9, bn: 1e9}[m[3]] || 1);
}
/* Werte einer Spalte, Art ist datum, zahl, chip oder text. Leere Felder (null) stehen immer unten */
function spalte(zeilen, i) {
  const c = zeilen.map(r => r.cells[i]), x = c.map(zellText), voll = x.filter(y => y && y !== '·');
  if (!voll.length || c.some(y => y.querySelector('button,input,select'))) return null;
  for (const [art, fn] of [['datum', datumWert], ['zahl', zahlWert]]) { const w = x.map(y => y && y !== '·' ? fn(y) : null); if (w.filter(y => y !== null).length === voll.length) return {art, w}; }
  if (c.every((y, k) => !x[k] || x[k] === '·' || y.children.length === 1 && y.firstElementChild.matches('.chip'))) return {art: 'chip', w: c.map((y, k) => { const e = y.querySelector('.chip'); return e && x[k] ? CHIPRANG.findIndex(k_ => e.classList.contains(k_)) + ' ' + x[k] : null; })};
  return {art: 'text', w: x.map(y => y && y !== '·' ? y : null)};
}
function listen(el) {
  if (!Z.seite || Z.seite.startsWith('Editor')) return;
  [...el.querySelectorAll('table.tbl')].forEach((tb, nr) => {
    if (tb.dataset.liste_ || tb.dataset.fest !== undefined || !tb.tHead) return; tb.dataset.liste_ = '1';
    const koepfe = [...tb.tHead.rows[0].cells], alle = [...tb.tBodies[0].rows], sp = koepfe.length;
    if (alle.some(r => r.cells.length !== sp)) return;
    alle.forEach(r => { if (sp && r.cells[0].querySelector('.person a[data-go="Profil"]') && !r.querySelector('input,select')) r.classList.add('zeile'); });
    if (alle.length < 5) return;
    const st = LISTEN[Z.seite + nr + koepfe.length] ||= {spalte: null, ab: false, filter: {}}, werte_ = koepfe.map((h, i) => h.children.length || !zellText(h) ? null : spalte(alle, i));
    const leiste = [], knopf = document.createElement('button'), zahl_ = document.createElement('span'), nichts = document.createElement('tr');
    nichts.innerHTML = `<td colspan="${sp}">${t('nichts passt zu dieser Auswahl')}</td>`;
    const zeig = () => {
      const w = st.spalte !== null && werte_[st.spalte]; let r = alle.map((x, i) => i);
      if (w) r.sort((a, b) => { const x = w.w[a], y = w.w[b]; if (x === null || y === null) return (x === null) - (y === null) || a - b;
        return ((typeof x === 'number' ? x - y : x.localeCompare(y, Z.sprache, {numeric: true})) * (st.ab ? -1 : 1)) || a - b; });
      const an = r.filter(i => leiste.every(([k, sel]) => !sel.value || (sel.value === OHNE ? werte_[k].w[i] === null : zellText(alle[i].cells[k]) === sel.value)));
      tb.tBodies[0].replaceChildren(...(an.length ? an.map(i => alle[i]) : [nichts]));
      koepfe.forEach((h, i) => { if (werte_[i]) h.setAttribute('aria-sort', st.spalte !== i ? 'none' : st.ab ? 'descending' : 'ascending'); });
      const eng = leiste.some(([, s]) => s.value); knopf.hidden = zahl_.hidden = !eng; zahl_.textContent = t('{a} von {b}', {a: an.length, b: alle.length});
    };
    koepfe.forEach((h, i) => { if (!werte_[i]) return; const zuerstAb = werte_[i].art === 'zahl' || werte_[i].art === 'datum'; h.tabIndex = 0;
      h.onclick = () => { if (st.spalte !== i) Object.assign(st, {spalte: i, ab: zuerstAb}); else if (st.ab === zuerstAb) st.ab = !zuerstAb; else st.spalte = null; zeig(); };
      h.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); h.onclick(); } }; });
    if (alle.length >= 15) {
      const reihe = document.createElement('div'); reihe.className = 'row'; const schon = [...document.querySelectorAll('select[data-setze]')].map(s => s.name);
      koepfe.forEach((h, i) => { const k = FILTER.find(x => t(x) === zellText(h)); if (!k || !werte_[i] || k === 'Partei' && schon.includes('partei')) return;
        const we = [...new Set(werte_[i].w.map((y, j) => y === null ? null : [y, zellText(alle[j].cells[i])]).filter(Boolean).sort((a, b) => a[0].localeCompare(b[0], Z.sprache)).map(y => y[1]))]; if (we.length < 2 || we.length > .7 * alle.length) return;
        const l = document.createElement('label'); l.className = 'field zeilenfeld'; l.innerHTML = tt(`<span>${zellText(h)}</span>${wahl('', [['', '§alle§'], ...(k === 'Amt' && werte_[i].w.includes(null) ? [[OHNE, '§ohne Amt§']] : []), ...we.map(y => [y, esc(y)])], st.filter[k] || '', {klasse: '', label: zellText(h)})}`);
        const s = l.querySelector('select'); s.dataset.nurliste = '1'; s.onchange = () => { st.filter[k] = s.value; zeig(); }; leiste.push([i, s, k]); reihe.append(l); });
      if (leiste.length) { knopf.type = 'button'; knopf.className = 'btn ghost'; knopf.textContent = t('Auswahl aufheben'); knopf.onclick = () => { leiste.forEach(([, s, k]) => { s.value = ''; st.filter[k] = ''; }); zeig(); }; reihe.append(zahl_, knopf); tb.closest('.scroll').before(reihe); }
    }
    zeig();
  });
}
