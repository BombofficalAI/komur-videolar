window.__sleep = ms => new Promise(r => setTimeout(r, ms));
window.__deep = function(sel, root = document, out = []) { root.querySelectorAll(sel).forEach(e => out.push(e)); root.querySelectorAll('*').forEach(e => { if (e.shadowRoot) window.__deep(sel, e.shadowRoot, out); }); return out; };
window.__pre = function(url) { window.__kb = null; window.__ke = null; fetch(url, {cache: 'no-store'}).then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.blob(); }).then(b => window.__kb = b).catch(e => window.__ke = String(e)); return 'started'; };
window.__st = () => window.__ke ? ('ERR ' + window.__ke) : (window.__kb ? ('ready ' + window.__kb.size) : 'loading');
window.__wait = async function(sec) { for (let i = 0; i < sec / 2 && !window.__kb && !window.__ke; i++) await __sleep(2000); return __st(); };
window.__go = async function(fname) {
  if (!window.__kb) return 'no blob';
  const inp = window.__deep('input[type=file]').find(i => i.name === 'Filedata');
  if (!inp) return 'no input';
  const dt = new DataTransfer(); dt.items.add(new File([window.__kb], fname, {type: 'video/mp4'})); inp.files = dt.files; inp.dispatchEvent(new Event('change', {bubbles: true}));
  for (let i = 0; i < 40; i++) { await __sleep(500);
    if (/yükleme sınırına|upload limit|Günlük yükleme/i.test(document.body.innerText)) return 'LIMIT';
    if (document.querySelectorAll('ytcp-uploads-dialog #textbox').length >= 2) return 'ok'; }
  return 'timeout';
};
window.__fill = async function(title, desc) {
  const tb = [...document.querySelectorAll('ytcp-uploads-dialog #textbox')];
  if (tb.length < 2) return 'no textbox';
  for (const [el, v] of [[tb[0], title], [tb[1], desc]]) { el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, v); await __sleep(300); }
  const nk = document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); nk?.click(); await __sleep(400);
  for (let i = 0; i < 3; i++) { document.querySelector('ytcp-uploads-dialog #next-button')?.click(); await __sleep(1500); }
  return 'filled ' + tb[0].innerText.slice(0, 50);
};
window.__schA = async function() {
  document.querySelector('ytcp-uploads-dialog #second-container-expand-button')?.click(); await __sleep(1200);
  document.querySelector('ytcp-uploads-dialog ytcp-datetime-picker #datepicker-trigger')?.click(); await __sleep(900);
  const di = __deep('input').find(e => e.closest('ytcp-date-picker') && /\d{4}/.test(e.value));
  if (!di) return 'no date input'; di.focus(); di.select(); return 'date focused ' + di.value;
};
window.__schB = async function() {
  await __sleep(500); window.getSelection().removeAllRanges();
  const ti = document.querySelector('ytcp-uploads-dialog ytcp-datetime-picker #time-of-day-container input'); ti.focus(); ti.select(); return 'time focused ' + ti.value;
};
window.__schC = async function(expDate, expTime) {
  await __sleep(600);
  const d = document.querySelector('ytcp-uploads-dialog ytcp-datetime-picker #datepicker-trigger')?.innerText.trim();
  const tm = document.querySelector('ytcp-uploads-dialog ytcp-datetime-picker #time-of-day-container input')?.value;
  const link = [...document.querySelectorAll('ytcp-uploads-dialog a')].map(a => a.href).find(h => /youtu\.be\//.test(h));
  if (d !== expDate || tm !== expTime) return 'MISMATCH ' + d + ' ' + tm + ' ' + link;
  document.querySelector('ytcp-uploads-dialog #done-button').click(); await __sleep(3000);
  const cl = [...document.querySelectorAll('ytcp-button, button')].find(b => /^\s*(Kapat|Close)\s*$/.test(b.innerText || '') && b.offsetParent);
  cl?.click(); await __sleep(800);
  return 'SCHEDULED ' + d + ' ' + tm + ' ' + link;
};
window.__busy = () => /Yüklenme yüzdesi|Yükleniyor %|Uploading/.test(document.body.innerText);
'helpers loaded';
