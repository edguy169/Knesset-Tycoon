/* Browserfassung. Ersetzt die Brücke zum Windows Fenster durch den Worker und zeigt, wie weit das Laden ist. */
'use strict';
(() => {
  const de = (navigator.language || 'en').toLowerCase().startsWith('de'), w = new Worker('kt_worker.js', {type: 'module'}), offen = new Map(); let n = 0, da;
  const bereit = new Promise(ja => { da = ja; });
  const T = {laden: de ? 'Das Spiel wird geladen' : 'Loading the game', starten: de ? 'Israel im Januar 2015 wird vorbereitet' : 'Preparing Israel in January 2015', fehler: de ? 'Das Spiel konnte nicht starten' : 'The game could not start'};
  const b = document.createElement('div'); b.id = 'ktladen'; b.style.cssText = 'position:fixed;inset:0;z-index:9999;background:#0038B8;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font:18px Heebo,sans-serif;text-align:center;padding:24px';
  b.innerHTML = '<div style="font-size:40px;font-weight:800">Knesset Tycoon</div><div id="ktschritt"></div><div style="width:min(360px,80vw);height:10px;border-radius:5px;background:#ffffff33;overflow:hidden"><div id="ktbalken" style="height:100%;width:3%;background:#fff;transition:width .8s"></div></div><div style="font-size:14px;opacity:.8">' + (de ? 'Beim ersten Mal dauert es länger. Deine Spielstände bleiben in diesem Browser.' : 'The first start takes longer. Your saved games stay in this browser.') + '</div>';
  document.documentElement.appendChild(b);   // neben body, die Seiten schreiben body neu
  w.onmessage = e => { const d = e.data;
    if (d.schritt) { const s = document.getElementById('ktschritt'); if (s) s.textContent = T[d.schritt] || ''; const x = document.getElementById('ktbalken'); if (x) x.style.width = d.anteil + '%'; if (d.schritt === 'fertig') { b.remove(); da(); } return; }
    if (d.fehler) { console.error(d.fehler); const s = document.getElementById('ktschritt'); if (s) s.textContent = T.fehler + '. ' + d.fehler.split('\n').filter(Boolean).pop(); return; }
    const [ja, nein] = offen.get(d.nr); offen.delete(d.nr); if ('e' in d) nein(new Error(d.e)); else ja(JSON.parse(d.x)); };
  w.onerror = e => { console.error(e); const s = document.getElementById('ktschritt'); if (s) s.textContent = T.fehler; };
  window.KTBROWSER = async (fn, ...args) => { await bereit; return new Promise((ja, nein) => { offen.set(++n, [ja, nein]); w.postMessage({nr: n, fn, args}); }); };
})();
