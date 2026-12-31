/* Porträts, Parteilogos, Zeichen der Ressorts und Flaggen, übertragen aus den Generatoren portraet.py und logos.py */
'use strict';
const HAUT = ['#F2CDB0', '#E8B995', '#D9A47C', '#C68B62', '#9A6540'];
const HAAR = ['#2B211B', '#4A3222', '#6B4A2F', '#B07A3C', '#D9B36A', '#9B4A2A', '#8B8F99', '#C9CCD3'];
const KLEID = ['#1F2A40', '#15171E', '#5B6270', '#4A4038', '#7A2E3A', '#2F5D62', '#D9D2C5'];
const SCHLIPS = ['#7A2E3A', '#B3261E', '#1F3A68', '#2E7DC1', '#2F5D4A', '#5A3E66', '#C58B1B', '#3D4A5C', '#15171E'];
const TUCH = ['#7A2E3A', '#2B3A67', '#3C5A8A', '#2F6F6A', '#6A4C93', '#B5651D', '#6B4A2F', '#15171E', '#F1EDE4'];
function bild(a, gr = 36, name = '') {
  a = {haut: HAUT[1], haar: HAAR[1], kleid: '#1F2A40', hemd: '#FFFFFF', schlips: '#7A2E3A', schnitt: 'blazer', breite: 20, frisur: 0, mund: 62, kopf: '', bart: '', ...(a || {})};
  const {haut, haar, kleid: kl, breite: b, frau} = a; if (a.kopf === 'gebunden') a.frisur = 2;
  let s = `<svg width="${gr}" height="${gr}" viewBox="0 0 100 100" role="img" aria-label="§Porträt {n}|n=${esc(name)}§" style="border-radius:50%;background:#DCE6F7;flex:none;vertical-align:middle">`;
  if (frau && a.frisur < 2 && a.kopf !== 'tuch') s += [`<path d="M22 44 Q21 11 50 11 Q79 11 78 44 Q80 58 76 68 Q70 73 63 70 L37 70 Q30 73 24 68 Q20 58 22 44 Z" fill="${haar}"/>`, `<path d="M22 44 Q21 11 50 11 Q79 11 78 44 Q82 66 80 88 Q71 95 63 88 L37 88 Q29 95 20 88 Q18 66 22 44 Z" fill="${haar}"/>`][a.frisur];
  if (frau && a.frisur === 3 && a.kopf !== 'tuch') s += `<path d="M25 48 Q21 12 50 12 Q79 12 75 48 Q73 55 69 54 L31 54 Q27 55 25 48 Z" fill="${haar}"/>`;
  if (frau && a.frisur === 2 && !['gebunden', 'tuch'].includes(a.kopf)) s += `<circle cx="50" cy="13" r="9" fill="${haar}"/>`;
  const rand = 'stroke="#0B1B3F" stroke-opacity=".18" stroke-width="1"', kragen = (h, tief) => `<path d="M39 71 L50 ${tief + 1} L61 71 Z" fill="${haut}"/><path d="M39 71 L50 ${tief} L61 71 L64 73 L50 104 L36 73 Z" fill="${h}"/>`;
  s += `<path d="M10 104 Q12 78 39 71 L61 71 Q88 78 90 104 Z" fill="${kl}"/>`;
  if (!frau || a.schnitt !== 'bluse') s += kragen(a.hemd, frau ? 85 : 86);   // Hemd oder Bluse unter Sakko und Blazer
  s += `<path d="M42 58 H58 V73 Q50 ${frau ? 88 : 80} 42 73 Z" fill="${haut}"/><path d="M42 62 Q50 72 58 62 V66 Q50 76 42 66 Z" fill="#0B1B3F" fill-opacity=".1"/>`;
  if (!frau) s += `<path d="M42 69 L50 79 L43 86 L37 73 Z M58 69 L50 79 L57 86 L63 73 Z" fill="${a.hemd}" ${rand}/>` + (a.krawatte ? `<path d="M47 79 H53 L52 84 H48 Z M48 84 H52 L55 104 H45 Z" fill="${a.schlips}"/>` : '');
  if (!frau || a.schnitt !== 'bluse') s += `<path d="M37 72 L30 82 L36 86 L33 90 L46 104 H50 Z M63 72 L70 82 L64 86 L67 90 L54 104 H50 Z" fill="${kl}"/><path d="M37 72 L30 82 L36 86 L33 90 L46 104 H50 Z M63 72 L70 82 L64 86 L67 90 L54 104 H50 Z" fill="#fff" fill-opacity=".1" ${rand}/>`;
  s += frau ? `<path d="M${50 - b} 40 Q${50 - b} 19 50 19 Q${50 + b} 19 ${50 + b} 40 Q${50 + b} 55 58 64 Q50 70 42 64 Q${50 - b} 55 ${50 - b} 40 Z" fill="${haut}"/>` : `<ellipse cx="50" cy="43" rx="${b}" ry="24" fill="${haut}"/>`;
  if (!frau || a.frisur === 2) s += `<ellipse cx="${50 - b}" cy="45" rx="3.5" ry="5" fill="${haut}"/><ellipse cx="${50 + b}" cy="45" rx="3.5" ry="5" fill="${haut}"/>`;
  if (a.bart === 'lang') s += `<path d="M${50 - b} 43 Q${49 - b} 76 50 91 Q${51 + b} 76 ${50 + b} 43 Q${44 + b} 56 50 54 Q${56 - b} 56 ${50 - b} 43 Z" fill="${haar}"/>`;
  if (a.bart === 'kurz') s += `<path d="M${50 - b} 44 Q${50 - b} 70 50 69 Q${50 + b} 70 ${50 + b} 44 Q${44 + b} 56 50 55 Q${56 - b} 56 ${50 - b} 44 Z" fill="${haar}"/>`;
  if (a.bart === 'schnurr') s += `<path d="M37 57 Q42 50 50 53 Q58 50 63 57 Q56 58 50 56 Q44 58 37 57 Z" fill="${haar}"/>`;
  if (frau && a.kopf === 'tuch') ;
  else if (frau) s += `<path d="M${49 - b} 42 Q30 17 50 17 Q70 17 ${51 + b} 42 Q${a.frisur ? 62 : 38} 34 50 25 Q40 34 ${49 - b} 42 Z" fill="${haar}"/>`;
  else s += [`<path d="M${49 - b} 40 Q26 15 50 15 Q74 15 ${51 + b} 40 Q64 28 50 28 Q36 28 ${49 - b} 40 Z" fill="${haar}"/>`,
    `<path d="M${49 - b} 40 Q24 13 56 13 Q76 17 ${51 + b} 40 Q66 30 40 25 Q34 30 ${49 - b} 40 Z" fill="${haar}"/>`,
    `<path d="M${49 - b} 46 Q${47 - b} 30 ${53 - b} 28 Q${54 - b} 38 ${52 - b} 46 Z M${51 + b} 46 Q${53 + b} 30 ${47 + b} 28 Q${46 + b} 38 ${48 + b} 46 Z" fill="${haar}"/>`, '',
    `<path d="M${48 - b} 43 Q21 9 52 9 Q79 10 ${52 + b} 43 L${47 + b} 42 Q${46 + b} 31 63 27 Q46 31 38 25 Q${55 - b} 33 ${53 - b} 42 L${48 - b} 43 Z" fill="${haar}"/>`][a.frisur] || '';
  if (a.falten) s += `<g stroke="#0B1B3F" stroke-opacity="${.1 + .07 * a.falten}" stroke-width="1.3" fill="none" stroke-linecap="round"><path d="M41 51.500 Q39.500 55 40 58 M59 51.500 Q60.500 55 60 58"/>${a.falten > 1 ? '<path d="M38 47.500 Q42 50 46 47.500 M54 47.500 Q58 50 62 47.500"/>' : ''}${a.falten > 2 ? '<path d="M41 31 Q50 28.500 59 31 M43 34 Q50 32 57 34"/>' : ''}</g>`;
  if (frau) s += `<path d="M38.500 41.500 L36.500 40 M39.500 40.200 L38.300 38.400 M61.500 41.500 L63.500 40 M60.500 40.200 L61.700 38.400" stroke="#22262F" stroke-width="1.3" stroke-linecap="round"/>${a.kopf === 'tuch' || a.kopf === 'gebunden' ? '' : `<circle cx="${51 - b}" cy="54" r="1.900" fill="#E3B23C"/><circle cx="${49 + b}" cy="54" r="1.900" fill="#E3B23C"/>`}`;
  s += `<circle cx="42" cy="43" r="2.2" fill="#22262F"/><circle cx="58" cy="43" r="2.2" fill="#22262F"/><path d="M37 37.5 Q42 35 46 37.5 M54 37.5 Q58 35 63 37.5" stroke="${haar}" stroke-width="${frau ? 1.5 : 2.2}" fill="none"/><path d="M50 45 L48.5 51 H51" stroke="#0B1B3F" stroke-opacity=".35" stroke-width="1.5" fill="none"/>`;
  s += frau ? `<path d="M43.500 57.500 Q47 55.500 50 57 Q53 55.500 56.500 57.500 Q50 ${a.mund + 1} 43.500 57.500 Z" fill="#B5383E"/>` : `<path d="M43 58 Q50 ${a.mund} 57 58" stroke="#8A4B3E" stroke-width="2.4" stroke-linecap="round" fill="none"/>`;
  if (a.brille) s += '<g fill="none" stroke="#22262F" stroke-width="1.6"><circle cx="42" cy="43" r="6.5"/><circle cx="58" cy="43" r="6.5"/><path d="M48.5 43 H51.5"/></g>';
  const t_ = a.tuch || '#7A2E3A';
  if (a.kopf === 'hut') s += `<path d="M${51 - b} 34 Q${46 - b} 44 ${50 - b} 52 Q${46 - b} 58 ${49 - b} 64 M${49 + b} 34 Q${54 + b} 44 ${50 + b} 52 Q${54 + b} 58 ${51 + b} 64" stroke="${haar}" stroke-width="2.6" fill="none" stroke-linecap="round"/><ellipse cx="50" cy="29" rx="33" ry="5.5" fill="#12141B"/><path d="M31 28 Q30 7 40 7 Q50 10 60 7 Q70 7 69 28 Z" fill="#1A1D26"/><path d="M31 23 Q50 28 69 23 L69 28 Q50 32 31 28 Z" fill="#2F3442"/>`;
  if (a.kopf === 'kippa' && [2, 3].includes(a.frisur)) s += `<path d="M35 25.500 Q37 15.500 50 15.500 Q63 15.500 65 25.500 Q50 30.500 35 25.500 Z" fill="${t_}"/><path d="M37.500 24.500 Q50 28.500 62.500 24.500" stroke="${t_ === '#F1EDE4' ? '#2B3A67' : '#fff'}" stroke-width="1.5" stroke-dasharray="2 2" fill="none"/>`;   // ohne Haare liegt sie direkt auf dem Kopf
  else if (a.kopf === 'kippa') s += `<path d="M34 21 Q50 6 66 21 Q50 27 34 21 Z" fill="${t_}"/><path d="M37 20.5 Q50 25 63 20.5" stroke="${t_ === '#F1EDE4' ? '#2B3A67' : '#fff'}" stroke-width="1.5" stroke-dasharray="2 2" fill="none"/>`;
  if (a.kopf === 'band') s += `<path d="M28 34 Q29 21 50 20 Q71 21 72 34 Q62 26 50 26 Q38 26 28 34 Z" fill="${t_}"/><path d="M31 29 Q50 19 69 29" stroke="#fff" stroke-opacity=".5" stroke-width="1.4" fill="none"/>`;
  if (a.kopf === 'gebunden') s += `<path d="M73 30 Q84 38 80 56 Q86 66 79 78 Q74 66 75 56 Q70 44 70 34 Z" fill="${t_}"/><path d="M27 38 Q22 8 50 6 Q78 8 73 38 Q64 25 50 25 Q36 25 27 38 Z" fill="${t_}"/><path d="M27 32 Q38 12 66 12 M28 36 Q42 18 73 24 M34 16 Q56 12 73 34" stroke="#fff" stroke-opacity=".45" stroke-width="1.6" fill="none"/><circle cx="74" cy="32" r="5" fill="${t_}" stroke="#0B1B3F" stroke-opacity=".25"/>`;
  if (a.kopf === 'tuch') s += `<path fill-rule="evenodd" d="M50 10 Q78 10 77 46 Q78 76 64 82 Q50 88 36 82 Q22 76 23 46 Q22 10 50 10 Z M50 25 Q33 26 33 44 Q33 65 50 66 Q67 65 67 44 Q67 26 50 25 Z" fill="${t_}" stroke="#0B1B3F" stroke-opacity=".15"/>`;
  return s + '</svg>';
}
const ST_ = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"';
const LOGO = {burg: '<path d="M6 20V9h2V6h2v3h4V6h2v3h2v11Z" fill="#fff"/><path d="M11 20v-4h2v4Z" fill="FF"/>',
  sonne: `<circle cx="12" cy="12" r="4" ${ST_}/><path d="M12 4v3M12 17v3M4 12h3M17 12h3M6.3 6.3l2.1 2.1M15.6 15.6l2.1 2.1M17.7 6.3l-2.1 2.1M8.4 15.6l-2.1 2.1" ${ST_}/>`,
  weg: `<path d="M8 20 11 4M16 20 13 4M12 7v2M12 12v2M12 17v2" ${ST_}/>`, morgen: `<path d="M4 17h16M7 17a5 5 0 0 1 10 0M12 5v3M5.5 9l2 2M18.5 9l-2 2" ${ST_}/>`,
  mensch: '<circle cx="12" cy="8" r="3" fill="#fff"/><path d="M6 19a6 6 0 0 1 12 0Z" fill="#fff"/>', haus: `<path d="M4 12 12 5l8 7M6.5 11v8h11v-8" ${ST_}/>`,
  keim: `<path d="M12 20v-8M12 13C7 13 6 9 6 6c4 0 6 3 6 7ZM12 11c0-3 2-5 6-5 0 3-2 6-6 6" ${ST_}/>`, krone: '<path d="M4 18V8l4 4 4-7 4 7 4-4v10Z" fill="#fff"/>',
  rolle: `<path d="M7 5v14M17 5v14M7 7h10v10H7M10 10h4M10 13h4" ${ST_}/>`, berge: '<path d="M3 19 9 8l4 6 2-3 6 8Z" fill="#fff"/>', blitz: '<path d="M13 3 6 13h5l-1 8 8-11h-5Z" fill="#fff"/>',
  zweig: `<path d="M12 20V9M12 12c-3 0-5-2-5-5 3 0 5 2 5 5ZM12 12c3 0 5-2 5-5-3 0-5 2-5 5M12 18c-3 0-4-1-5-3M12 18c3 0 4-1 5-3" ${ST_}/>`, rede: `<path d="M4 6h16v9h-8l-4 4v-4H4Z" ${ST_}/>`,
  baum: `<path d="M12 21v-7" ${ST_}/><circle cx="12" cy="9" r="5.5" fill="#fff"/>`, ruf: `<path d="M5 10v4h3l8 4V6l-8 4Z" fill="#fff"/><path d="M19 10v4" ${ST_}/>`,
  schild: '<path d="M12 3 5 6v6c0 5 3 7 7 9 4-2 7-4 7-9V6Z" fill="#fff"/>', zelt: `<path d="M4 19 12 5l8 14ZM12 5v14" ${ST_}/>`, fahne: `<path d="M7 21V4h11l-3 4 3 4H7" ${ST_}/>`,
  ringe: `<circle cx="9" cy="12" r="5" ${ST_}/><circle cx="15" cy="12" r="5" ${ST_}/>`, vier: '<circle cx="8" cy="8" r="3" fill="#fff"/><circle cx="16" cy="8" r="3" fill="#fff"/><circle cx="8" cy="16" r="3" fill="#fff"/><circle cx="16" cy="16" r="3" fill="#fff"/>',
  welle: `<path d="M3 10q4.500-5 9 0t9 0M3 16q4.500-5 9 0t9 0" ${ST_}/>`, bogen: `<path d="M5 20V11a7 7 0 0 1 14 0v9M5 20h14" ${ST_}/>`, pfeil: `<path d="M12 20V5M6 11l6-6 6 6" ${ST_}/>`, raute: '<path d="M12 3 20 12 12 21 4 12Z" fill="#fff"/>'};
function logoZeichen(z_, farbe, g = 40, name = '') {
  if (z_ && String(z_).startsWith('data:image/')) return `<img src="${esc(z_)}" width="${g}" height="${g}" alt="§Logo {n}|n=${esc(name)}§" style="flex:none;border-radius:22%;object-fit:contain;background:#fff">`;
  return `<svg width="${g}" height="${g}" viewBox="0 0 24 24" role="img" aria-label="§Logo {n}|n=${esc(name)}§" style="flex:none;border-radius:22%;background:${farbe}">${(LOGO[z_] || LOGO.raute).replace('FF', farbe)}</svg>`;
}
const logo = (p, g = 40) => logoZeichen(PA(p).logo, PA(p).farbe, g, PA(p).name);
const RESS = {'Religionsangelegenheiten': '<path d="M6 4h9l3 3v13H6ZM9 11h6M9 15h6"/>', 'Bildung': '<path d="M3 9l9-4 9 4-9 4ZM7 11v5c3 2 7 2 10 0v-5"/>', 'Verteidigung': '<path d="M12 3 5 6v6c0 5 3 7 7 9 4-2 7-4 7-9V6Z"/>',
  'Gesundheit': '<path d="M10 4h4v6h6v4h-6v6h-4v-6H4v-4h6Z"/>', 'Inneres': '<path d="M4 20V9l8-5 8 5v11ZM10 20v-6h4v6"/>', 'Finanzen': '<path d="M4 7h16v10H4ZM12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4"/>',
  'Außen': '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>', 'Bau, Verkehr und Infrastruktur': '<path d="M5 20V8h8v12M13 12h6v8M3 20h18M8 11h2M8 15h2"/>',
  'Justiz': '<path d="M12 4v16M7 20h10M5 7h14M5 7l-2 6h4ZM19 7l-2 6h4Z"/>', 'Wirtschaft und Soziales': '<path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7"/>', 'Amt des Ministerpräsidenten': '<path d="M4 9l8-5 8 5M4 20h16M6 9v9M10 9v9M14 9v9M18 9v9"/>'};
const ress = (r, g = 22) => `<svg width="${g}" height="${g}" viewBox="0 0 24 24" aria-hidden="true" style="flex:none" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${RESS[r] || ''}</svg>`;
const FLAGGE_ISRAEL = '<path fill="#fff" d="M0 0h220v160H0z"/><path fill="#0038B8" d="M0 15h220v25H0zM0 120h220v25H0z"/><path d="M110 51 135 94H85ZM110 109 85 66h50Z" fill="none" stroke="#0038B8" stroke-width="5.5"/>';
const FLAGGEN = ['<rect width="150" height="100" fill="#fff"/><rect width="150" height="22" fill="#2E86DE"/><rect y="78" width="150" height="22" fill="#2F8F5B"/>',
  '<rect width="50" height="100" fill="#2E86DE"/><rect x="50" width="50" height="100" fill="#fff"/><rect x="100" width="50" height="100" fill="#2F8F5B"/>',
  '<rect width="150" height="100" fill="#fff"/><path d="M0 100 L75 30 L150 100 Z" fill="#C9A66B"/><circle cx="75" cy="30" r="14" fill="#E0A100"/>',
  '<rect width="150" height="100" fill="#2E86DE"/><path d="M0 60 Q37 45 75 60 T150 60 V100 H0 Z" fill="#fff"/><path d="M0 78 Q37 63 75 78 T150 78 V100 H0 Z" fill="#2F8F5B"/>'];
