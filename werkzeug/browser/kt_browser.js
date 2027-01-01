/* Browserfassung. Ersetzt die Brücke zum Windows Fenster durch den Worker und zeigt, wie weit das Laden ist. */
'use strict';
(() => {
  const de = (() => { try { return localStorage.getItem('ktsprache') === 'de'; } catch { return false; } })(), w = new Worker('kt_worker.js', {type: 'module'}), offen = new Map(); let n = 0, da;
  const bereit = new Promise(ja => { da = ja; });
  const T = {laden: de ? 'Das Spiel wird geladen' : 'Loading the game', starten: de ? 'Israel im Januar 2015 wird vorbereitet' : 'Preparing Israel in January 2015', fehler: de ? 'Das Spiel konnte nicht starten' : 'The game could not start'};
  const b = document.createElement('div'); b.id = 'ktladen'; b.style.cssText = 'position:fixed;inset:0;z-index:9999;background:#0038B8;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font:18px Heebo,sans-serif;text-align:center;padding:24px';
  b.innerHTML = '<div style="font-size:40px;font-weight:800">Knesset Tycoon</div><div id="ktschritt"></div><div style="width:min(360px,80vw);height:10px;border-radius:5px;background:#ffffff33;overflow:hidden"><div id="ktbalken" style="height:100%;width:3%;background:#fff;transition:width .8s"></div></div><div style="font-size:14px;opacity:.8">' + (de ? 'Beim ersten Mal dauert es länger. Deine Spielstände bleiben in diesem Browser.' : 'The first start takes longer. Your saved games stay in this browser.') + '</div>';
  document.documentElement.appendChild(b);   // neben body, die Seiten schreiben body neu
  /* Vollbild. Das Feld auf einer Webseite ist oft viel kleiner als der Bildschirm, das Spiel braucht etwa 1280 mal 720 */
  const D = document, geht = () => !!(D.fullscreenEnabled || D.webkitFullscreenEnabled), voll = () => D.fullscreenElement || D.webkitFullscreenElement;
  const an = async () => { const h = D.documentElement; try { await (h.requestFullscreen ? h.requestFullscreen({navigationUI: 'hide'}) : h.webkitRequestFullscreen()); } catch (e) { console.warn('Vollbild nicht erlaubt', e); } };
  const knopf = D.createElement('button'), name = de ? 'Vollbild' : 'Full screen'; knopf.type = 'button'; knopf.id = 'ktvoll'; knopf.title = knopf.ariaLabel = name;
  knopf.style.cssText = 'position:fixed;right:14px;bottom:14px;z-index:9000;width:44px;height:44px;border-radius:8px;border:1px solid #0038B8;background:#fff;color:#0038B8;cursor:pointer;display:none;align-items:center;justify-content:center;box-shadow:0 2px 10px #0b1b3f40';
  knopf.innerHTML = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M2 7V2h5M13 2h5v5M18 13v5h-5M7 18H2v-5"/></svg>';
  const zeige = () => { knopf.style.display = geht() && !voll() && innerHeight < screen.height - 4 ? 'flex' : 'none'; };
  knopf.onclick = an; for (const x of ['fullscreenchange', 'webkitfullscreenchange']) D.addEventListener(x, zeige); addEventListener('resize', zeige);
  const start = () => {
    const fertig = () => { b.remove(); D.documentElement.appendChild(knopf); zeige(); };
    if (!geht() || voll() || (innerWidth >= 1200 && innerHeight >= 660)) return fertig();
    b.innerHTML = '<div style="font-size:40px;font-weight:800">Knesset Tycoon</div><button type="button" style="min-height:56px;padding:0 32px;border:0;border-radius:10px;background:#fff;color:#0038B8;font:700 20px Heebo,sans-serif;cursor:pointer">' + (de ? 'Im Vollbild spielen' : 'Play in full screen') + '</button><button type="button" style="min-height:44px;padding:0 20px;border:1px solid #ffffff99;border-radius:8px;background:none;color:#fff;font:600 15px Heebo,sans-serif;cursor:pointer">' + (de ? 'Hier im kleinen Feld spielen' : 'Play here in the small window') + '</button>';
    const [v, h] = b.querySelectorAll('button'); v.onclick = async () => { await an(); fertig(); }; h.onclick = fertig; };
  w.onmessage = e => { const d = e.data;
    if (d.schritt) { const s = document.getElementById('ktschritt'); if (s) s.textContent = T[d.schritt] || ''; const x = document.getElementById('ktbalken'); if (x) x.style.width = d.anteil + '%'; if (d.schritt === 'fertig') { da(); start(); } return; }
    if (d.fehler) { console.error(d.fehler); const s = document.getElementById('ktschritt'); if (s) s.textContent = T.fehler + '. ' + d.fehler.split('\n').filter(Boolean).pop(); return; }
    const [ja, nein] = offen.get(d.nr); offen.delete(d.nr); if ('e' in d) nein(new Error(d.e)); else ja(JSON.parse(d.x)); };
  w.onerror = e => { console.error(e); const s = document.getElementById('ktschritt'); if (s) s.textContent = T.fehler; };
  window.KTBROWSER = async (fn, ...args) => { await bereit; if (fn === 'sprache_setzen') try { localStorage.setItem('ktsprache', args[0]); } catch { } return new Promise((ja, nein) => { offen.set(++n, [ja, nein]); w.postMessage({nr: n, fn, args}); }); };
})();
