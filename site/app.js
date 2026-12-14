{
const C = MI.core, IT = MI.items, MO = MI.mons, W = MI.world, N = C.names;
const $ = s => document.querySelector(s);
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num = v => typeof v === 'number' ? v.toLocaleString('en-US', {maximumFractionDigits: 3}) : (v ?? '');
const im = (src, cls = '') => src ? `<img src="${esc(src)}" alt="" loading="lazy" ${cls ? `class="${cls}"` : ''} onerror="this.style.visibility='hidden'">` : '';
const AREA = {}; W.forEach(c => c.areas.forEach(a => AREA[a.id] = {...a, cat: c.n}));
const SECTIONS = [
  ['items', 'Items', 'img/Icons/Bank_64.webp'], ['equipment', 'Trang bị', 'img/Icons/Combat_64.webp'],
  ['world', 'Thế giới & quái', 'img/Icons/Combat.webp'], ['shop', 'Shop', 'img/Icons/Shop.webp'],
  ['quests', 'Quest', 'img/Icons/Quests.webp'], ['progress', 'Tiến trình', 'img/Icons/CompletionLog.webp']];
const st = {page: '', tab: 0, items: {type: '', q: '', p: 0, sort: 'n'}, eq: {slot: '', q: ''}, area: null};

/* ---------- tham chiếu item/quái/khu vực ---------- */
function ref(name, pre = '', post = '') {
  const r = N[name];
  if (!r) return null;
  const [k, id, src] = r;
  const inner = `${im(src)}${pre ? `<span class="qty">${esc(pre)}</span>` : ''}${esc(name)}${post ? `<span class="qty">${esc(post)}</span>` : ''}`;
  if (k === 'i') return `<a class="r" data-i="${id}">${inner}</a>`;
  if (k === 'm') return `<a class="r" data-m="${id}">${inner}</a>`;
  if (k === 'a') return `<a class="r" href="#world" data-a="${esc(id)}">${inner}</a>`;
  return `<span class="r">${inner}</span>`;
}
const PART = /^(\d[\d,.–-]*× ?|\d+% )?(.+?)((?: ×[\d,–-]+)?(?: \([^()]*\))?)$/;
function linkPart(t) {
  const m = t.match(PART);
  if (m) { const r = ref(m[2], m[1] || '', m[3] || ''); if (r) return r; }
  const c = t.match(/^([^:]{2,40}): (.+)$/);            // "Smithing: Copper Dagger", "Drop: Golbin (4.3%)"
  if (c) { const r = linkPart(c[2]); if (r !== esc(c[2])) return `<span class="muted">${esc(c[1])}:</span> ${r}`; }
  return ref(t) || esc(t);
}
function linkify(cell) {
  if (!cell || /<(?!br>)/.test(cell)) return cell;          // đã có HTML → giữ nguyên
  const txt = cell.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
  if (N[txt]) return ref(txt);
  const parts = txt.split(/(, |; |<br>)/);
  if (parts.length === 1) return linkPart(txt);
  // ghép lại các mảnh có dấu phẩy trong tên (vd "Kythiss, the Venom Queen")
  let out = '', buf = '';
  for (let i = 0; i < parts.length; i += 2) {
    const piece = buf ? buf + parts[i - 1] + parts[i] : parts[i];
    if (!N[piece.replace(PART, '$2')] && i + 2 < parts.length && N[(piece + parts[i + 1] + parts[i + 2]).replace(PART, '$2')]) { buf = piece; continue; }
    buf = '';
    out += linkPart(piece) + (i + 1 < parts.length ? (parts[i + 1] === '<br>' ? '<br>' : esc(parts[i + 1])) : '');
  }
  return out;
}

/* ---------- bảng ---------- */
const TB = [];
const plain = h => String(h).replace(/<[^>]+>/g, '').replace(/&amp;/g, '&');
function table(h, rows, opts = {}) {
  const id = TB.length;
  TB.push({h, rows, view: rows, sort: -1, dir: 1, link: opts.link !== false});
  const f = rows.length > 15 ? `<div class="tf"><input type="search" data-tf="${id}" placeholder="Lọc bảng…"><span id="tc${id}">${rows.length} dòng</span></div>` : '';
  return `${f}<div class="tw"><table data-t="${id}"><thead>${thead(id)}</thead><tbody>${tbody(id)}</tbody></table></div>`;
}
function thead(id) { const t = TB[id]; return '<tr>' + t.h.map((x, i) => `<th data-c="${i}"${t.sort === i ? ` data-d="${t.dir}"` : ''}>${x}</th>`).join('') + '</tr>'; }
function tbody(id) {
  const t = TB[id];
  return t.view.map(r => '<tr>' + r.map(c => {
    const p = plain(c), n = /^-?[\d,.]+(%|s|m|h)?$/.test(p.trim());
    return `<td${n ? ' class="n"' : ''}>${t.link ? linkify(c) : c}</td>`;
  }).join('') + '</tr>').join('');
}
function redraw(id) {
  const el = document.querySelector(`table[data-t="${id}"]`);
  el.tHead.innerHTML = thead(id); el.tBodies[0].innerHTML = tbody(id);
  const c = $('#tc' + id); if (c) c.textContent = `${TB[id].view.length} dòng`;
}
function sortTable(id, c) {
  const t = TB[id];
  t.dir = t.sort === c ? -t.dir : 1; t.sort = c;
  const key = v => { const p = plain(v).replace(/,/g, '').trim(); const n = parseFloat(p); return /^-?\d/.test(p) && !isNaN(n) ? n : p.toLowerCase(); };
  t.view = [...t.view].sort((a, b) => { const A = key(a[c]), B = key(b[c]); if (A === '') return 1; if (B === '') return -1;
    return (typeof A === 'number' && typeof B === 'number' ? A - B : String(A).localeCompare(String(B))) * t.dir; });
  redraw(id);
}
function filterTable(id, q) {
  const t = TB[id], ws = q.toLowerCase().split(/\s+/).filter(Boolean);
  t.view = t.rows.filter(r => { const s = plain(r.join(' ')).toLowerCase(); return ws.every(w => s.includes(w)); });
  if (t.sort >= 0) { t.dir = -t.dir; sortTable(id, t.sort); } else redraw(id);
}

/* ---------- block từ markdown ---------- */
function blocks(arr, depth = 0) {
  const gs = arr.filter(b => b.g).length;
  let gi = 0;
  return arr.map(b => {
    if (b.p) return `<p>${b.p}</p>`;
    if (b.q) return `<p class="q">${b.q}</p>`;
    if (b.h) return `<h3 class="h">${b.h}</h3>`;
    if (b.ul) return `<ul>${b.ul.map(x => `<li>${linkify(x)}</li>`).join('')}</ul>`;
    if (b.t) return table(b.t.h, b.t.r);
    if (b.ig) return itemGrid(b.ig);
    if (b.g) {
      const open = gs <= 3 || gi++ < 1;
      const rows = b.b.filter(x => x.t).reduce((s, x) => s + x.t.r.length, 0);
      return `<details class="g"${open ? ' open' : ''}><summary>${b.g}${rows ? ` <small>${rows} dòng</small>` : ''}</summary><div class="gb">${blocks(b.b, depth + 1)}</div></details>`;
    }
    return '';
  }).join('');
}
const itemCard = i => { const r = IT[i]; return `<button class="card" type="button" data-i="${i}">${im(r.img)}<span><b>${esc(r.n)}</b><small>${esc(r.slot || r.type)}${r.sell ? ` · ${num(r.sell)} GP` : ''}</small></span></button>`; };
const itemGrid = ids => `<div class="grid">${ids.map(itemCard).join('')}</div>`;

/* ---------- khung trang ---------- */
function hero(title, src, chips = []) {
  return `<div class="hero">${src ? im(src) : ''}<div><h1>${esc(title)}</h1><div class="chips">${chips.filter(Boolean).map(c => `<span class="chip">${c}</span>`).join('')}</div></div></div>`;
}
function tabbed(tabs) { // tabs: [{t, img?, html: fn}]
  if (st.tab >= tabs.length) st.tab = 0;
  const bar = `<div class="tabs" role="tablist">${tabs.map((t, i) => `<button type="button" role="tab" data-tab="${i}" aria-selected="${i === st.tab}">${t.img ? im(t.img) : ''}${esc(t.t)}</button>`).join('')}</div>`;
  return bar + `<div class="body">${tabs[st.tab].html()}</div>`;
}
const docTabs = p => (p?.tabs || []).map(t => ({t: t.t, img: t.img, html: () => blocks(t.b)}));
function loadPage(id) {
  if (MI.pages[id]) return Promise.resolve(MI.pages[id]);
  return new Promise(res => { const s = document.createElement('script'); s.src = `data/pages/${id}.js`; s.onload = () => res(MI.pages[id]); s.onerror = () => res(null); document.body.append(s); });
}

/* ---------- các trang ---------- */
function home() {
  const sk = g => `<h3 class="h">${g}</h3><div class="sk">${C.skills.filter(s => s.group === g).map(s =>
    `<a class="card" href="#skill-${s.id}">${im(s.img)}<span><b>${esc(s.n)}</b><small>Mở: ${esc(s.unlock)}</small></span></a>`).join('')}</div>`;
  const counts = [[C.skills.length, 'skill'], [IT.length, 'item'], [MO.length, 'quái'], [W.reduce((s, c) => s + c.areas.length, 0), 'khu vực & dungeon']];
  return hero('Melvor Idle II', 'img/Logo_V3_64.webp', [`Bản <b>${esc(C.version)}</b>`, `Steam build <b>${esc(C.build)}</b>`, ...counts.map(([n, l]) => `<b>${num(n)}</b> ${l}`)]) +
    `<div class="body">${C.groups.map(sk).join('')}<h3 class="h">Dữ liệu</h3><div class="sk">${SECTIONS.map(([id, n, src]) => `<a class="card" href="#${id}">${im(src)}<span><b>${n}</b></span></a>`).join('')}</div></div>`;
}
function skillPage(s, p) {
  return hero(s.n, s.img, [`Nhóm <b>${s.group}</b>`, `Mở khoá: <b>${esc(s.unlock)}</b>`, `Cap <b>${C.max}</b>`, s.pet && `Pet <b>${esc(s.pet)}</b>`, s.ranks && `<b>${s.ranks}</b> mastery rank`, s.tasks && `<b>${num(s.tasks)}</b> mastery task`]) +
    tabbed(docTabs(p));
}
function itemsPage() {
  const S = st.items, types = [...new Set(IT.map(r => r.type))].sort();
  const ws = S.q.toLowerCase().split(/\s+/).filter(Boolean);
  let list = IT.map((r, i) => i).filter(i => (!S.type || IT[i].type === S.type) &&
    (!ws.length || ws.every(w => (IT[i]._s ??= [IT[i].n, IT[i].type, IT[i].slot, IT[i].desc, ...IT[i].bonus].join(' ').toLowerCase()).includes(w))));
  if (S.sort === 'sell') list.sort((a, b) => (IT[b].sell || 0) - (IT[a].sell || 0));
  else list.sort((a, b) => IT[a].n.localeCompare(IT[b].n));
  const per = 120, pages = Math.max(1, Math.ceil(list.length / per)); if (S.p >= pages) S.p = 0;
  return hero('Items', 'img/Icons/Bank_64.webp', [`<b>${num(IT.length)}</b> item`, 'Bấm item để xem nguồn có và chỗ dùng']) +
    `<div class="body"><div class="bar"><input type="search" id="iq" placeholder="Tìm tên, mô tả, bonus…" value="${esc(S.q)}">
     <select id="isort"><option value="n">Tên A–Z</option><option value="sell"${S.sort === 'sell' ? ' selected' : ''}>Giá bán cao</option></select>
     <span class="muted">${num(list.length)} item</span></div>
     <div class="bar">${['', ...types].map(t => `<button class="pill" type="button" data-it="${esc(t)}" aria-pressed="${t === S.type}">${t || 'Tất cả'} <span class="muted">${t ? IT.filter(r => r.type === t).length : ''}</span></button>`).join('')}</div>
     ${itemGrid(list.slice(S.p * per, S.p * per + per))}
     <div class="pager"><button type="button" data-ip="-1"${S.p ? '' : ' disabled'}>Trước</button><span>Trang ${S.p + 1}/${pages}</span><button type="button" data-ip="1"${S.p < pages - 1 ? '' : ' disabled'}>Sau</button></div></div>`;
}
function equipTab() {
  const S = st.eq, eq = IT.map((r, i) => i).filter(i => IT[i].type === 'Equipment');
  const slots = [...new Set(eq.map(i => IT[i].slot))].sort();
  const ws = S.q.toLowerCase().split(/\s+/).filter(Boolean);
  const list = eq.filter(i => (!S.slot || IT[i].slot === S.slot) && ws.every(w => [IT[i].n, IT[i].req, ...IT[i].bonus].join(' ').toLowerCase().includes(w)));
  const rows = list.map(i => { const r = IT[i]; return [ref(r.n) || esc(r.n), esc(r.style ? `${r.slot} · ${r.style}` : r.slot), esc(r.req),
    r.stats.map(s => `${esc(s[0])} <b>${esc(s[1])}</b>`).join('<br>'), r.bonus.map(esc).join('<br>'), esc(r.set || ''), num(r.sell)]; });
  return `<div class="bar"><input type="search" id="eqq" placeholder="Lọc theo tên, yêu cầu, bonus…" value="${esc(S.q)}"><span class="muted">${list.length} món</span></div>
    <div class="bar">${['', ...slots].map(s => `<button class="pill" type="button" data-es="${esc(s)}" aria-pressed="${s === S.slot}">${s || 'Tất cả'}</button>`).join('')}</div>` +
    table(['Tên', 'Slot', 'Yêu cầu', 'Chỉ số', 'Bonus', 'Set', 'Giá bán'], rows, {link: false});
}
function worldMap() {
  if (!st.area || !AREA[st.area]) st.area = W.find(c => c.areas.length)?.areas[0].id;
  const a = AREA[st.area];
  const tree = W.map(c => `<details${c.areas.some(x => x.id === st.area) ? ' open' : ''}><summary>${im(c.img)}${esc(c.n)}<small>${c.areas.length}</small></summary>${
    c.areas.map(x => `<button type="button" data-area="${esc(x.id)}"${x.id === st.area ? ' aria-current="true"' : ''}>${im(x.img)}<span>${esc(x.n)}<small>${esc(x.kind === 'Dungeon' ? 'Dungeon · ' : '')}${esc(x.diff)}${x.ens.length ? ` · lv ${Math.min(...x.ens.map(i => MO[i].lv))}–${Math.max(...x.ens.map(i => MO[i].lv))}` : ''}</small></span></button>`).join('')}</details>`).join('');
  const mons = a.ens.map(i => { const m = MO[i]; return `<button class="mon" type="button" data-m="${i}">${im(m.img)}<span><b>${esc(m.n)}</b><small>Lv ${m.lv} · HP ${num(m.hp)}</small><small>Max hit ${num(m.maxhit)} · ${esc(m.style)} · ${m.spd}s</small></span></button>`; }).join('');
  const info = [a.req && `<p><b>Mở khoá:</b> ${linkify(esc(a.req))}</p>`, a.pas.length && `<p><b>Passive:</b></p><ul>${a.pas.map(p => `<li>${esc(p)}</li>`).join('')}</ul>`,
    a.eff && `<p><b>Hiệu ứng khu vực:</b> ${esc(a.eff)}</p>`, a.rw && `<p><b>Phần thưởng:</b> ${linkify(esc(a.rw))}</p>`].filter(Boolean).join('');
  return `<div class="world"><div class="tree">${tree}</div><div>
    <div class="cover" style="background-image:url('${esc(a.img)}')"><div><h2>${esc(a.n)}</h2><div class="chips"><span class="chip">${esc(a.cat)}</span><span class="chip">${esc(a.kind)}</span><span class="chip">${esc(a.diff)}</span><span class="chip">${a.ens.length} quái</span></div></div></div>
    ${info}${mons ? `<div class="mgrid">${mons}</div>` : '<p class="muted">Khu vực này chưa có quái trong bản hiện tại.</p>'}</div></div>`;
}
function monsterTable() {
  const rows = MO.map((m, i) => [`<a class="r" data-m="${i}">${im(m.img)}${esc(m.n)}</a>`, num(m.lv), num(m.hp), num(m.maxhit), num(m.spd), esc(m.style), esc(m.el), num(m.arm), num(m.ward), esc(m.loc.join(', '))]);
  return table(['Quái', 'Lv', 'HP', 'Max hit', 'Tốc đánh (s)', 'Style', 'Element', 'Armour', 'Ward', 'Ở đâu'], rows, {link: false});
}
function xpTab() {
  const rows = []; let p = 0, prev = 0;
  for (let L = 1; L <= 120; L++) { if (L > 1) p += Math.floor(L - 1 + 300 * 2 ** ((L - 1) / 7)); const x = Math.floor(p / 4); rows.push([String(L), num(x), num(x - prev), L === C.max ? 'Cap Early Access' : L === 120 ? 'Cap bản full (dự kiến)' : '']); prev = x; }
  return `<p>XP(L) = floor( Σ floor(i + 300·2^(i/7)) / 4 ), i = 1…L−1. Level ${C.max} = <b>13,034,431</b> XP; nửa chặng đường tới 99 là level 92.</p>` + table(['Level', 'Tổng XP', 'XP từ level trước', 'Ghi chú'], rows, {link: false});
}

/* ---------- drawer chi tiết ---------- */
function openDrawer(h) { $('#drawer').innerHTML = `<button class="x" type="button" aria-label="Đóng">✕</button>${h}`; $('#drawer').hidden = false; $('#scrim').hidden = false; $('#drawer').scrollTop = 0; }
function closeDrawer() { $('#drawer').hidden = true; $('#scrim').hidden = true; }
const list = (title, arr, f = x => linkify(esc(x))) => arr && arr.length ? `<h4>${title} (${arr.length})</h4><ul>${arr.map(x => `<li>${f(x)}</li>`).join('')}</ul>` : '';
const dropLi = ([i, q, p]) => i >= 0 ? `${ref(IT[i].n, '', ` ×${q}`) || esc(IT[i].n)} <span class="muted">${esc(p)}</span>` : '?';
function itemDrawer(i) {
  const r = IT[i];
  const stats = r.stats.map(s => `<div class="stat"><small>${esc(s[0])}</small><b>${esc(s[1])}</b></div>`).join('');
  openDrawer(`<header>${im(r.img)}<div><h2>${esc(r.n)}</h2><div class="chips"><span class="chip">${esc(r.type)}</span>${r.slot ? `<span class="chip">${esc(r.slot)}</span>` : ''}${r.style ? `<span class="chip">${esc(r.style)}</span>` : ''}<span class="chip">Bán <b>${num(r.sell ?? 0)}</b> GP</span></div></div></header>
    ${r.desc ? `<p class="desc">${esc(r.desc)}</p>` : ''}${stats ? `<div class="stats">${stats}</div>` : ''}
    ${r.req ? `<h4>Yêu cầu</h4><p>${linkify(esc(r.req))}</p>` : ''}${list('Bonus', r.bonus, esc)}
    ${r.spec ? `<h4>Special attack</h4><p>${esc(r.spec)}</p>` : ''}${r.set ? `<h4>Thuộc set</h4><p>${esc(r.set)}</p>` : ''}
    ${list('Mở ra được', r.open, dropLi)}${list('Nguồn có', r.src)}${list('Dùng cho', r.use)}`);
}
function monDrawer(i) {
  const m = MO[i];
  const S = [['Combat lv', m.lv], ['HP', m.hp], ['Max hit', m.maxhit], ['Tốc đánh', m.spd + 's'], ['Style', m.style], ['Element', m.el], ['Damage', m.dt], ['Armour', m.arm], ['Ward', m.ward], ['Power rating', m.pow], ['Protection', m.prot]];
  openDrawer(`<header>${im(m.img)}<div><h2>${esc(m.n)}</h2><div class="chips">${m.loc.map(l => `<span class="chip">${ref(l) || esc(l)}</span>`).join('')}</div></div></header>
    <div class="stats">${S.map(([k, v]) => `<div class="stat"><small>${k}</small><b>${esc(num(v))}</b></div>`).join('')}</div>
    <h4>Level</h4><p>${Object.entries(m.levels).map(([k, v]) => `${esc(k)} <b>${v}</b>`).join(' · ')}</p>
    ${list('Đòn đánh', m.hits, h => `${esc(h[0])}${h[1] ? ' / ' + esc(h[1]) : ''}: max hit <b>${h[2]}</b>`)}
    ${m.gp ? `<h4>Tiền rơi</h4><p>${esc(m.gp)}</p>` : ''}${list('Luôn rơi', m.fixed, dropLi)}${list('Drop table', m.drops, dropLi)}
    ${list('Special attack', m.spec, esc)}${list('Passive', m.pas, esc)}`);
}

/* ---------- router ---------- */
function nav() {
  const g = C.groups.map(gr => `<h4>${gr}</h4>` + C.skills.filter(s => s.group === gr).map(s => `<a href="#skill-${s.id}"${st.page === 'skill-' + s.id ? ' aria-current="page"' : ''}>${im(s.img)}${esc(s.n)}</a>`).join('')).join('');
  $('#nav').innerHTML = `<a href="#home"${st.page === 'home' ? ' aria-current="page"' : ''}>${im('img/Logo_V3_64.webp')}Trang chủ</a>${g}<h4>Dữ liệu</h4>` +
    SECTIONS.map(([id, n, src]) => `<a href="#${id}"${st.page === id ? ' aria-current="page"' : ''}>${im(src)}${n}</a>`).join('');
}
async function render() {
  TB.length = 0;
  const id = st.page, main = $('#main');
  let h;
  if (id.startsWith('skill-')) {
    const s = C.skills.find(x => 'skill-' + x.id === id);
    h = s ? skillPage(s, await loadPage(id)) : '<p class="body">Không tìm thấy skill.</p>';
  } else if (id === 'items') h = itemsPage();
  else if (id === 'equipment') h = hero('Trang bị', 'img/Icons/Combat_64.webp', ['Chỉ số, yêu cầu, bonus và set']) + tabbed([{t: 'Theo slot', html: equipTab}, ...docTabs(await loadPage('equipment'))]);
  else if (id === 'world') h = hero('Thế giới & quái', 'img/Icons/Combat.webp', [`<b>${MO.length}</b> quái`, `<b>${Object.keys(AREA).length}</b> khu vực & dungeon`]) +
    tabbed([{t: 'Bản đồ', html: worldMap}, {t: 'Danh sách quái', html: monsterTable}, ...docTabs(await loadPage('world'))]);
  else if (id === 'shop') h = hero('Shop', 'img/Icons/Shop.webp', ['Giá, điều kiện mở bán, thứ nhận được']) + tabbed(docTabs(await loadPage('shop')));
  else if (id === 'quests') { const p = await loadPage('quests'); h = hero('Quest', 'img/Icons/Quests.webp', ['Bước, yêu cầu, phần thưởng']) + tabbed(docTabs(p)); }
  else if (id === 'progress') h = hero('Tiến trình', 'img/Icons/CompletionLog.webp', ['Mastery Guild, pet, Astrology, mở khoá, XP']) + tabbed([...docTabs(await loadPage('progress')), {t: 'Bảng XP', html: xpTab}]);
  else h = home();
  main.innerHTML = h;
  nav();
}
function go() {
  const [p, t] = location.hash.slice(1).split('/');
  const page = p || 'home';
  if (page !== st.page) { st.page = page; st.tab = 0; scrollTo(0, 0); }
  if (t !== undefined && !isNaN(+t)) st.tab = +t;
  $('#side').classList.remove('open');
  closeDrawer();
  render();
}

/* ---------- sự kiện ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-i],[data-m],[data-a],[data-tab],[data-it],[data-ip],[data-es],[data-area],th[data-c],.x,#scrim,#menu');
  if (!t) return;
  if (t.matches('.x,#scrim')) return closeDrawer();
  if (t.id === 'menu') { const o = $('#side').classList.toggle('open'); t.setAttribute('aria-expanded', o); return; }
  if (t.dataset.i !== undefined) { e.preventDefault(); return itemDrawer(+t.dataset.i); }
  if (t.dataset.m !== undefined) { e.preventDefault(); return monDrawer(+t.dataset.m); }
  if (t.dataset.a !== undefined) { e.preventDefault(); st.area = t.dataset.a; closeDrawer(); if (st.page !== 'world') location.hash = 'world'; else { st.tab = 0; render(); } return; }
  if (t.dataset.tab !== undefined) { st.tab = +t.dataset.tab; history.replaceState(null, '', `#${st.page}/${st.tab}`); render(); return; }
  if (t.dataset.it !== undefined) { st.items.type = t.dataset.it; st.items.p = 0; render(); return; }
  if (t.dataset.ip !== undefined) { st.items.p += +t.dataset.ip; render(); scrollTo(0, 0); return; }
  if (t.dataset.es !== undefined) { st.eq.slot = t.dataset.es; render(); return; }
  if (t.dataset.area !== undefined) { st.area = t.dataset.area; render(); return; }
  if (t.dataset.c !== undefined) sortTable(+t.closest('table').dataset.t, +t.dataset.c);
});
let timer;
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.tf !== undefined) return filterTable(+t.dataset.tf, t.value);
  if (t.id === 'iq' || t.id === 'eqq') {
    clearTimeout(timer);
    timer = setTimeout(() => { if (t.id === 'iq') { st.items.q = t.value; st.items.p = 0; } else st.eq.q = t.value;
      render().then(() => { const n = $('#' + t.id); n.focus(); n.setSelectionRange(n.value.length, n.value.length); }); }, 180);
  }
  if (t.id === 'gq') gsearch(t.value);
});
document.addEventListener('change', e => { if (e.target.id === 'isort') { st.items.sort = e.target.value; render(); } });
document.addEventListener('keydown', e => { if (e.key === 'Escape') { closeDrawer(); $('#gres').hidden = true; } });

/* ---------- tìm nhanh toàn cục ---------- */
const KIND = {i: 'item', m: 'quái', a: 'khu vực'};
const ALL = Object.entries(N).filter(([, r]) => KIND[r[0]]).map(([n, r]) => [n, r, n.toLowerCase()]).concat(C.skills.map(s => [s.n, ['s', s.id, s.img], s.n.toLowerCase()]));
function gsearch(q) {
  const box = $('#gres'); q = q.trim().toLowerCase();
  if (!q) { box.hidden = true; return; }
  const res = ALL.filter(x => x[2].includes(q)).sort((a, b) => (b[2].startsWith(q) - a[2].startsWith(q)) || a[0].length - b[0].length).slice(0, 16);
  box.innerHTML = res.length ? res.map(([n, [k, id, src]]) => k === 's' ? `<a href="#skill-${id}">${im(src)}${esc(n)}<small>skill</small></a>` :
    `<a href="#" data-${k}="${esc(id)}">${im(src)}${esc(n)}<small>${KIND[k]}</small></a>`).join('') : '<a>Không thấy</a>';
  box.hidden = false;
}
document.addEventListener('click', e => { if (!e.target.closest('.gsearch')) $('#gres').hidden = true; else if (e.target.closest('#gres a')) { $('#gres').hidden = true; $('#gq').value = ''; } });

addEventListener('hashchange', go);
go();
}
