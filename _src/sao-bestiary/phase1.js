
// ===================== 第 1 段改版：背景塔、主頁斜卡、公告、浮動清單、全站搜尋、手機底部導覽 =====================
const VICON = k => { const i = ATLAS.k['v_' + k]; if (i === undefined) return ''; const x = i % ATLAS.C, y = Math.floor(i / ATLAS.C); return `<i class="sp" style="background-position:${x / (ATLAS.C - 1) * 100}% ${y / (ATLAS.R - 1) * 100}%"></i>`; };

// ---------- 公告 ----------
const NEWS = [
  {id: 'n1127', d: '2026/11/26', t: '地城排隊系統與錯誤修正', s: '地城滿了會自動排隊；這週末飾品數值將全面重做。', b: [
    '地城排隊：地城滿了，隊伍會自動排隊，排隊時可以繼續在樓層玩。名次顯示在畫面右上角，輪到時倒數 10 秒自動進場；要退出用聊天室的按鈕或 /dungeon queue leave。',
    '飾品：官方預告 11/28–29 這個週末會重做飾品數值，讓每種飾品的定位更明確，並整體重新平衡。',
    '萬聖節：鉤爪改成只有弓箭手能用；南瓜炸彈爆炸範圍變大，還會留下痕跡。',
    '物品：換伺服器時飾品不會再被複製或消失；紫水晶套裝 4 件效果修好；午夜斗篷又可以拿去拍賣場賣。',
    '任務：主線和樓層任務在對話中斷線卡住的問題修好；第 3 層任務 8 放的水晶換伺服器不會再消失。',
    '啟動器：連線無限循環的問題修好。']},
  {id: 'n1100', d: '2026/11', t: '等級上限、地城條件與鑰匙價格', s: '等級上限 13→16→20；地城要先做到倒數第二個主線。', b: [
    '等級上限：一開始 Lv. 13，打完狗頭人地城升到 16，打完牛頭人之王升到 20。',
    '樓層地城要先做到該層「倒數第二個主線任務」才能進（第 1 層是第 35 個）。沒做完，地城入口的告示牌會顯示紅色鎖頭。',
    '地城可以少人開，難度會依人數調整；但還是要有鑰匙。',
    '考古學家賣的鑰匙：狗頭人 5,000 col、Melliona（蜂巢）1,750 col、死靈法師 2,000 col、牛頭人之王 10,000 col（進場就消耗）。',
    '第 3 層的神秘商人賣 14 種飾品，每個 65,000 col，每天最多買 1 個、每週最多 2 個。']}
];
function renderNews() {
  return NEWS.map(n => `<details class="news" id="${n.id}" ${state.newsOpen === n.id ? 'open' : ''}><summary><span class="nd">${esc(n.d)}</span><b>${esc(n.t)}</b><span class="ns">${esc(n.s)}</span></summary><ul>${n.b.map(x => `<li>${esc(x)}</li>`).join('')}</ul></details>`).join('');
}

// ---------- 主頁：斜邊拼接的圖卡 ----------
const HOME_CARDS = [
  ['mobs', '怪物', () => `${MOBS.length} 隻`, 'icon', '阿爾巴爾之牙', 'linear-gradient(135deg,hsl(350 60% 42%),hsl(18 70% 48%))'],
  ['items', '物品欄', () => `${invAll().length} 件`, 'icon', '生命藥水 I', 'linear-gradient(135deg,hsl(270 45% 45%),hsl(300 45% 55%))'],
  ['map', '地圖', () => '第 1–3 層', 'v', 'map', 'linear-gradient(135deg,hsl(150 45% 30%),hsl(170 50% 40%))'],
  ['dungeons', '地城', () => `${DG.length} 座`, 'v', 'ominous_key', 'linear-gradient(135deg,hsl(225 35% 28%),hsl(250 35% 42%))'],
  ['quests', '任務', () => `${new Set(MQ.map(r => r[3])).size + SQ.length} 個`, 'v', 'writable_book', 'linear-gradient(135deg,hsl(32 70% 40%),hsl(45 80% 50%))'],
  ['craft', '配方', () => `${Object.keys(RECIPES).length} 種`, 'v', 'crafting_table', 'linear-gradient(135deg,hsl(20 45% 35%),hsl(30 50% 48%))'],
  ['places', '商店・NPC', () => `${EO.filter(p => ['商店・製作', '收購商', 'NPC'].includes(p.c)).length} 個`, 'v', 'emerald', 'linear-gradient(135deg,hsl(160 50% 28%),hsl(140 45% 40%))'],
  ['bosses', '世界王', () => `${ARGO.bosses.length} 隻`, 'v', 'nether_star', 'linear-gradient(135deg,hsl(280 40% 25%),hsl(330 45% 40%))'],
  ['classes', '職業', () => `${ARGO.classes.length} 種`, 'v', 'diamond_sword', 'linear-gradient(135deg,hsl(200 55% 35%),hsl(190 60% 45%))'],
  ['guild', '公會', () => '準備中', 'v', 'bell', 'linear-gradient(135deg,hsl(210 15% 35%),hsl(210 15% 50%))']];
function renderHome() {
  const card = ([r, n, c, kind, ic, bg], i) => `<a class="hc ${i % 2 ? 'hc-r' : 'hc-l'}" href="#${r}" style="--bg:${bg}"><span class="hc-ic">${kind === 'icon' ? ICON_HTML(ic) : VICON(ic)}</span><span class="hc-t"><b>${n}</b><small>${c()}</small></span></a>`;
  const rows = []; for (let i = 0; i < HOME_CARDS.length; i += 2) rows.push(`<div class="hc-row">${card(HOME_CARDS[i], 0)}${HOME_CARDS[i + 1] ? card(HOME_CARDS[i + 1], 1) : ''}</div>`);
  return `<section class="hero2"><div class="sub">SWORD ART ONLINE · AINCRAD</div><h1>艾恩葛朗特圖鑑</h1>
    <button class="hero-search" data-gsopen="1"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg><span>搜尋怪物、物品、NPC、任務…</span><kbd>/</kbd></button></section>
    <section class="hcards">${rows.join('')}</section>
    <section class="home-news"><div class="hn-h"><h2>官方公告</h2><a href="#news">全部公告 ›</a></div>${NEWS.slice(0, 3).map(n => `<a class="hn" href="#news" data-newsopen="${n.id}"><span class="nd">${esc(n.d)}</span><b>${esc(n.t)}</b><span class="ns">${esc(n.s)}</span></a>`).join('')}</section>`;
}

// ---------- 全站搜尋 ----------
function gsResults(q) {
  q = norm(q); if (!q) return [];
  const out = [];
  const push = (g, arr) => { if (arr.length) out.push([g, arr.slice(0, 8), arr.length]); };
  push('怪物', MOBS.filter(m => match(q, m.n, m.ne, m.r)).map(m => ({t: m.n, s: `第 ${m.f} 層 · ${m.r || ''}`, k: 'mob|' + m.n, ic: m.d[0] ? ICON_HTML(m.d[0].i) : ''})));
  push('物品', invAll().filter(x => match(q, x.n)).map(x => ({t: x.n, s: [x.rar, x.lv ? 'Lv ' + x.lv : '', x.cat].filter(Boolean).join(' · '), k: 'item|' + x.n, ic: ICON_HTML(x.n)})));
  push('NPC・地點', EO.filter(p => p.c !== '怪物' && p.c !== 'Boss' && match(q, p.n, p.o)).map(p => ({t: p.n, s: `第 ${p.f} 層 · ${p.c}`, k: 'eo|' + EO.indexOf(p), ic: VICON(p.c === '地區' ? 'map' : p.c === '收購商' ? 'emerald' : 'name_tag')})));
  const qs = [...new Set(MQ.map(r => r[3]))].filter(t => match(q, t)).map(t => ({t, s: '主線任務', k: 'quest|' + t, ic: VICON('writable_book')}))
    .concat(SQ.filter(s => match(q, s.npc, s.task)).map(s => ({t: s.task, s: `支線 · ${s.npc}`, k: 'quest|' + s.npc, ic: VICON('writable_book')})));
  push('任務', qs);
  push('地城', DG.filter(d => match(q, d.n, d.en || '')).map(d => ({t: d.n, s: `第 ${d.f} 層地城`, k: 'dg|' + d.n, ic: VICON('ominous_key')})));
  return out;
}
function gsRender() {
  const q = $('#gsq').value, res = gsResults(q);
  $('#gsres').innerHTML = !q ? `<p class="gs-empty">輸入名稱，中文、英文、法文都可以。</p>` : res.length ? res.map(([g, arr, n]) => `<div class="gs-g"><h4>${g}<small>${n}</small></h4>${arr.map(r => `<button class="gs-r" data-gs="${esc(r.k)}"><span class="gs-ic">${r.ic}</span><span><b>${esc(r.t)}</b><small>${esc(r.s)}</small></span></button>`).join('')}</div>`).join('')
    : `<p class="gs-empty">找不到「${esc(q)}」。換個字試試，或只打其中兩個字。</p>`;
}
function gsOpen() { const o = $('#gsov'); o.classList.add('on'); const i = $('#gsq'); i.value = ''; gsRender(); setTimeout(() => i.focus(), 30); }
function gsClose() { $('#gsov').classList.remove('on'); }
function gsGo(k) {
  const [t, v] = [k.slice(0, k.indexOf('|')), k.slice(k.indexOf('|') + 1)]; gsClose();
  if (t === 'mob') go('mobs', v);
  else if (t === 'item') { const x = invDB()[v]; state.icat = x ? x.cat : ''; state.invSel = v; state.invF = null; state.qs.items = ''; lastRoute = null; go('items'); }
  else if (t === 'eo') { const p = EO[+v]; if (p.c === '地區') { state.mapFloor = p.f; state.region = +v; state.terrain = false; lastRoute = null; go('map'); } else go('places', p.n); }
  else if (t === 'quest') { state.qType = MQ.some(r => r[3] === v) ? 'main' : 'side'; go('quests', v); }
  else if (t === 'dg') go('dungeons', v);
}

// ---------- 浮動清單 ----------
function listMats() {   // 把清單展開成需要的材料：能製作的就拆成材料，其他就是本身
  const need = {};
  Object.entries(list).forEach(([n, e]) => { if (e.done) return; const r = RECIPES[n];
    if (r && r.mats && r.mats.length) r.mats.forEach(([m, q]) => need[m] = (need[m] || 0) + q * e.qty);
    else need[n] = (need[n] || 0) + e.qty; });
  return need;
}
function srcLine(n, q) {
  const it = ITEMS[n], x = invDB()[n];
  if (it && it.src[0]) { const b = it.src[0]; return `打 ${esc(b.m.n)}（${esc(b.p)}）${b.v && b.v < 100 ? ` · 約 ${Math.ceil(q * 100 / b.v)} 隻` : ''}`; }
  if (x && x.buy[0]) return `向 ${esc(x.buy[0].p.n)} 買 · ${esc(x.buy[0].price)}`;
  if (x && x.craft[0]) return `在 ${esc(x.craft[0].p.n)} 製作`;
  return '還沒有取得方式的資料';
}
function renderDock() {
  const names = Object.keys(list), need = listMats(), left = names.filter(n => !list[n].done).length;
  $('#dockn').textContent = left || '';
  if (!state.dockOpen) return;
  $('#dockbody').innerHTML = !names.length ? `<div class="dk-empty"><b>清單是空的</b><p>在物品、配方或掉落物上按「＋ 加入清單」，這裡會幫你算材料和要打哪隻怪。</p></div>`
    : `<div class="dk-sec"><h4>目標 · ${left}/${names.length}</h4>${names.map(n => { const e = list[n]; return `<div class="dk-row ${e.done ? 'done' : ''}"><button class="check ${e.done ? 'on' : ''}" data-done="${esc(n)}" aria-label="標記完成">${e.done ? '✓' : ''}</button><span class="dk-ic">${ICON_HTML(n)}</span><button class="dk-n" data-iv="${esc(n)}">${esc(n)}</button><span class="step"><button data-dec="${esc(n)}" aria-label="減少">−</button><span>${e.qty}</span><button data-inc="${esc(n)}" aria-label="增加">＋</button></span><button class="x" data-del="${esc(n)}" aria-label="移除">×</button></div>`; }).join('')}</div>
    <div class="dk-sec dk-mats ${state.dockFlash ? 'flash' : ''}"><h4>需要的材料</h4>${Object.entries(need).map(([m, q]) => `<div class="dk-m"><span class="dk-ic">${ICON_HTML(m)}</span><span class="dk-mn"><b>${esc(m)} <em>×${q}</em></b><small>${srcLine(m, q)}</small></span></div>`).join('') || '<p class="foot">全部完成了 🎉</p>'}</div>
    <div class="dk-foot"><button class="btn-ghost" id="clearList">清空</button></div>`;
  state.dockFlash = false;
}
function dockToggle(open) { state.dockOpen = open === undefined ? !state.dockOpen : open; $('#dock').classList.toggle('open', state.dockOpen); renderDock(); }

// ---------- 背景：自己畫的艾恩葛朗特浮游城，慢慢轉 ----------
async function initTower() {
  const cv = $('#bgsky'); if (!cv || cv.dataset.on) return; cv.dataset.on = 1;
  try {
    const [T] = await (THREEP = THREEP || Promise.all([import('three'), import('three/addons/OrbitControls.js')]));
    const small = innerWidth < 760, ren = new T.WebGLRenderer({canvas: cv, antialias: !small, alpha: true});
    ren.setPixelRatio(Math.min(devicePixelRatio, small ? 1 : 1.5));
    const sc = new T.Scene(); sc.fog = new T.Fog(0xcfe7f7, 60, 150);
    const cam = new T.PerspectiveCamera(32, 1, 1, 400);
    const tower = new T.Group(); sc.add(tower);
    const N = small ? 22 : 30, H = 1.9;
    const slabM = new T.MeshLambertMaterial({color: 0x8da1b5}), topM = new T.MeshLambertMaterial({color: 0x86a889}), coreM = new T.MeshLambertMaterial({color: 0x5d6f82}), pilM = new T.MeshLambertMaterial({color: 0x748a9f});
    const PILS = small ? 12 : 20, pil = new T.InstancedMesh(new T.CylinderGeometry(.16, .16, H, 6), pilM, N * PILS), m4 = new T.Matrix4(); let pi = 0;
    for (let i = 0; i < N; i++) {
      const r = 19 - i * (13 / N), y = i * H;
      const slab = new T.Mesh(new T.CylinderGeometry(r, r * 1.01, .5, 56), slabM); slab.position.y = y; tower.add(slab);
      const top = new T.Mesh(new T.CylinderGeometry(r * .985, r * .985, .06, 56), topM); top.position.y = y + .28; tower.add(top);
      const core = new T.Mesh(new T.CylinderGeometry(r * .82, r * .84, H, 40, 1, true), coreM); core.position.y = y + H / 2; tower.add(core);
      for (let k = 0; k < PILS; k++) { const a = k / PILS * Math.PI * 2 + i * .2; m4.makeTranslation(Math.cos(a) * r * .95, y + H / 2, Math.sin(a) * r * .95); pil.setMatrixAt(pi++, m4); }
    }
    pil.count = pi; tower.add(pil);
    for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, c = new T.Mesh(new T.ConeGeometry(.9, 4 + (k % 3) * 2, 6), coreM); c.rotation.x = Math.PI; c.position.set(Math.cos(a) * 17, -2.5 - (k % 3), Math.sin(a) * 17); tower.add(c); }
    const spire = new T.Mesh(new T.ConeGeometry(4, 8, 24), slabM); spire.position.y = N * H + 3.5; tower.add(spire);
    // 雲
    const cc = document.createElement('canvas'); cc.width = cc.height = 128; const g = cc.getContext('2d'), gr = g.createRadialGradient(64, 64, 4, 64, 64, 64);
    gr.addColorStop(0, 'rgba(255,255,255,.9)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    const cm = new T.SpriteMaterial({map: new T.CanvasTexture(cc), transparent: true, depthWrite: false, opacity: .75}), clouds = [];
    for (let k = 0; k < (small ? 8 : 16); k++) { const s = new T.Sprite(cm), a = Math.random() * Math.PI * 2, d = 24 + Math.random() * 18; s.position.set(Math.cos(a) * d, -6 + Math.random() * 14, Math.sin(a) * d); const w = 16 + Math.random() * 18; s.scale.set(w, w * .45, 1); sc.add(s); clouds.push([s, a, d]); }
    sc.add(new T.HemisphereLight(0xffffff, 0x9ab0c4, 1.5)); const sun = new T.DirectionalLight(0xfff4e0, 1.3); sun.position.set(-30, 40, 20); sc.add(sun);
    const size = () => { const w = innerWidth, h = innerHeight; ren.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
      const off = w > 900 ? -18 : 0; cam.position.set(off, 22, 92); cam.lookAt(off, 24, 0); };
    size(); addEventListener('resize', size);
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches, clk = new T.Clock();
    const loop = () => { if (!document.hidden) { const t = clk.getElapsedTime(); tower.rotation.y = t * .04; clouds.forEach(([s, a, d], k) => { const b = a + t * .01 * (k % 2 ? 1 : -1); s.position.x = Math.cos(b) * d; s.position.z = Math.sin(b) * d; }); ren.render(sc, cam); } if (!still) requestAnimationFrame(loop); };
    loop(); cv.classList.add('on');
  } catch (e) { /* 沒有 WebGL 就只顯示天空漸層 */ }
}
