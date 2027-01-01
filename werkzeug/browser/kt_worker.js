/* Der Rechenkern im Browser. Python läuft in diesem Worker, die Seite schickt dieselben Aufrufe wie an das Fenster unter Windows. */
import { loadPyodide } from './pyodide/pyodide.js';
let py, bruecke, speichern = Promise.resolve();
const SICHERT = new Set(['sichern', 'loeschen', 'importieren', 'optionen_setzen', 'sprache_setzen', 'tutorial_setzen', 'szenario_sichern', 'zug_beenden']);
const sag = (schritt, anteil) => postMessage({schritt, anteil});
const abgleich = lesen => new Promise((ja, nein) => py.FS.syncfs(lesen, e => e ? nein(e) : ja()));
async function hole(pfad) { const r = await fetch(pfad); if (!r.ok) throw new Error(pfad + ' ' + r.status); return new Uint8Array(await r.arrayBuffer()); }
const bereit = (async () => {
  sag('laden', 5);
  const [p, numpy, spiel] = await Promise.all([loadPyodide({indexURL: new URL('./pyodide/', import.meta.url).href}), hole('./numpy.zip'), hole('./spiel.zip')]);
  py = p; sag('laden', 45);
  py.unpackArchive(numpy, 'zip', {extractDir: py.runPython('import site;site.getsitepackages()[0]')}); py.unpackArchive(spiel, 'zip', {extractDir: '/spiel'});
  py.FS.mkdirTree('/daten'); py.FS.mount(py.FS.filesystems.IDBFS, {}, '/daten');
  try { await abgleich(true); } catch (e) { console.error('Speicher des Browsers nicht lesbar', e); }
  sag('starten', 60); await new Promise(r => setTimeout(r, 50));
  bruecke = py.runPython(`
import os, sys, json, traceback, warnings
warnings.filterwarnings("ignore"); sys.path.insert(0, "/spiel"); os.chdir("/spiel"); os.environ["KNESSET_ORDNER"] = "/daten"; os.environ["KT_AUS"] = "bchance_c"
from oberflaeche import bruecke as _br
_br.sprache_vorgabe = lambda: "en"   # im Browser startet jeder auf Englisch, wer umstellt, behält seine Wahl
from oberflaeche.bruecke import Bruecke
_b = Bruecke()
from kern import api   # rechnet die Starteichung, solange der Ladebildschirm steht
def _ruf(fn, args):
    if fn.startswith("_") or not callable(getattr(_b, fn, None)): raise ValueError(fn)
    return json.dumps(getattr(_b, fn)(*json.loads(args)), ensure_ascii=False, allow_nan=False)
_ruf`);
  sag('fertig', 100);
})();
bereit.catch(e => postMessage({fehler: String(e && e.message || e).slice(-1500)}));
let reihe = bereit;
onmessage = e => { const {nr, fn, args} = e.data; reihe = reihe.catch(() => {}).then(async () => {
  await bereit;
  try { const x = bruecke(fn, JSON.stringify(args)); if (SICHERT.has(fn)) { speichern = speichern.then(() => abgleich(false)).catch(f => console.error('Speichern im Browser ging nicht', f)); if (fn !== 'zug_beenden') await speichern; } postMessage({nr, x}); }
  catch (f) { postMessage({nr, e: String(f && f.message || f).slice(-1500)}); }
}); };
