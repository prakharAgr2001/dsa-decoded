// ---- story kit (shared by WR12+; copied into each scenes.js by webreels/_kit/build.sh) ----
const EMO = n => `<img src="../../brand/emoji/${n}.svg" style="width:1em;height:1em;vertical-align:-.12em">`;
const TT = (S, w, f = .3, n = 1) => { try { return S.T(w, n); } catch (e) { return S.dur * f; } };
const MK = (S, sel, at) => S.$(sel).style.setProperty('--m', S.P(at - .1, .35));
function POP(S, sel, at, snd = 'pop', from = .7) { const e = S.$(sel), p = S.P(at, .3, back); e.style.opacity = clamp(p); e.style.transform = `scale(${from + (1 - from) * clamp(p)})`; if (snd && S.on(at)) S.sfx(at, snd); return p; }
function STAMP(S, sel, at, rot = -8) { const e = S.$(sel), p = S.P(at, .22, back); e.style.opacity = clamp(p * 2); e.style.transform = `rotate(${rot}deg) scale(${1.6 - .6 * clamp(p)})`; if (S.on(at)) S.sfx(at, 'thud'); }
function TYPE(S, sel, txt, at, d) { const k = Math.floor(txt.length * S.P(at, d, x => x)); S.$(sel).innerHTML = txt.slice(0, k).replace(/</g, '&lt;') + (k < txt.length && S.on(at) ? '<span class="caret"></span>' : ''); if (S.on(at) && k < txt.length && Math.floor(S.t * 20) % 2) S.sfx(S.t, 'click'); }
function COUNT(S, sel, a, b, at, d, f = fmt, e = eio) { S.$(sel).textContent = f(a + (b - a) * S.P(at, d, e)); }
function SHAKE(S, sel, at, amp = 12, len = .6) { const k = S.on(at) ? Math.max(0, 1 - (S.t - at) / len) : 0; S.$(sel).style.translate = `${amp * k * Math.sin(S.t * 80)}px ${amp * .5 * k * Math.cos(S.t * 63)}px`; }
function IN(S, sel, at, dy = 60) { const e = S.$(sel), p = S.P(at, .35); e.style.opacity = p; e.style.transform = `translateY(${dy * (1 - p)}px)`; return p; }
const SWITCHES = (n, cols, w = 84) => `<div class="sws" style="width:${cols * (w + 18)}px">${'<span class="sw"></span>'.repeat(n)}</div>`;
function SETSW(S, on) { S.$$('.sw').forEach((s, i) => s.classList.toggle('on', i < on)); }
const WIN = (title, body, cls = '') => `<div class="win ${cls}"><div class="wt"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span>${title}</span></div><div class="wb">${body}</div></div>`;
// ---- end kit ----
// S2E01 Number of Islands, notebook style. Grid and counts checked in spec.py (node: 4 islands, 9 land cells).
const G_BLUE = '#1f3fa8', G_RED = '#d0312d', G_GRN = '#1e8a4c', G_INK = '#262626', G_GRY = '#8a8476';
const G_G = [[1, 1, 0, 0, 0], [1, 1, 0, 1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]];
const G_ISL = [[0, 0, -1, -1, -1], [0, 0, -1, 1, 1], [-1, -1, 2, -1, -1], [-1, -1, -1, 3, 3]];
const G_COL = [G_BLUE, G_GRN, G_RED, G_INK];
const G_X = 130, G_Y = 520, G_CS = 150;
const gx = c => G_X + c * G_CS, gy = r => G_Y + r * G_CS;
const G_ORDER = [[[0, 0], [0, 1], [1, 0], [1, 1]], [[1, 3], [1, 4]], [[2, 2]], [[3, 3], [3, 4]]]; // flood order per island
const G_CELLS = G_G.map((row, r) => row.map((v, c) => `<div class="gc" id="g${r}${c}" style="left:${gx(c)}px;top:${gy(r)}px;width:${G_CS}px;height:${G_CS}px;color:${v ? G_BLUE : G_GRY}">${v}</div>`).join('')).join('');
const G_PTR = `<div class="gptr" id="gptr" style="left:${gx(0) - 14}px;top:${gy(0) - 14}px;width:${G_CS + 28}px;height:${G_CS + 28}px"></div>`;
const G_CNT = `<div class="hw red b" id="cnt" style="left:${G_X}px;top:${G_Y + 4 * G_CS + 40}px;font-size:70px;opacity:0">count = 0</div>`;
const HC = (id, y, sz, txt, cls = '') => `<div style="position:absolute;left:0;right:0;top:${y}px;text-align:center"><span class="hw ${cls}" id="${id}" style="position:relative;display:inline-block;font-size:${sz}px">${txt}</span></div>`;
const SVG = inner => `<svg class="ink" viewBox="0 0 1080 1920">${inner}</svg>`;
const H = (id, x, y, sz, txt, cls = '') => `<div class="hw ${cls}" id="${id}" style="left:${x}px;top:${y}px;font-size:${sz}px">${txt}</div>`;
const J = (s, k, a = 7) => (R(s * 7.31 + k) - .5) * a;
const ln = (x1, y1, x2, y2, s) => `M${x1} ${y1} Q${(x1 + x2) / 2 + J(s, 1, 6)} ${(y1 + y2) / 2 + J(s, 2, 6)} ${x2} ${y2}`;
const rr = (x, y, w, h, s) => `M${x + J(s, 1)} ${y + J(s, 2)} L${x + w + J(s, 3)} ${y + J(s, 4)} L${x + w + J(s, 5)} ${y + h + J(s, 6)} L${x + J(s, 7)} ${y + h + J(s, 8)} L${x + J(s, 9) + 4} ${y + J(s, 10) - 5}`;
const P = (id, d, col, w = 5) => `<path id="${id}" d="${d}" pathLength="1" stroke="${col}" stroke-width="${w}"/>`;
function WRITE(S, id, at, dur = .5) { const e = S.$('#' + id); if (at < 0) { e.style.opacity = 1; e.style.clipPath = 'none'; return; } const p = S.P(at, Math.max(.12, dur * .8), x => x);
  e.style.opacity = p > 0 ? 1 : 0; e.style.clipPath = `inset(-30px ${100 - 100 * p}% -30px -30px)`; if (S.on(at)) S.sfx(at, 'click'); }
function DRAW(S, id, at, dur = .4) { const e = S.$('#' + id); if (at < 0) { e.style.strokeDashoffset = 0; return; } e.style.strokeDashoffset = 1 - S.P(at, dur * .8, eo); if (S.on(at)) S.sfx(at, 'swish'); }
function GRID(S, at, colour) { for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { const e = S.$(`#g${r}${c}`); const t = at < 0 ? -1 : at + (r * 5 + c) * .04;
  e.style.opacity = t < 0 || S.on(t) ? 1 : 0; if (colour) { const k = G_ISL[r][c]; e.style.color = k < 0 ? G_GRY : G_COL[k]; } } }
function SINK(S, r, c, at) { const e = S.$(`#g${r}${c}`); const on = at < 0 || S.on(at); e.classList.toggle('sunk', on); if (on) e.style.color = G_GRY; }

const SCENES = [
 { // 0 hook
  html: `<div class="sticky" id="st">${H('o1', 60, 50, 38, 'OFFER LETTER', 'gry b')}${H('o2', 60, 110, 48, 'SDE-2 · Amazon · India', 'blk')}${H('o3', 60, 200, 190, '₹40 LPA', 'red mk')}</div>
   ${SVG(P('c0', ln(470, 640, 470, 640, 3), G_RED, 6) + P('u0', ln(150, 990, 1000, 984, 5), G_BLUE, 5))}
   ${H('a1', 150, 900, 46, 'Asked in Amazon interviews · 2025', 'b')}${H('a2', 150, 1030, 62, '→ this exact question', 'red b')}${H('a3', 150, 1140, 34, 'salary: AmbitionBox range for Amazon SDE-2', 'gry')}`,
  draw(S) { const p = S.P(0, .35, back); S.$('#st').style.opacity = clamp(p); S.$('#st').style.translate = `0 ${60 * (1 - clamp(p))}px`;
    WRITE(S, 'o1', .05, .15); WRITE(S, 'o2', .1, .3); WRITE(S, 'o3', TT(S, 'lakh', .2) - .25, .4); DRAW(S, 'u0', TT(S, 'Amazon', .3), .3);
    WRITE(S, 'a1', TT(S, 'exact', .55) - .45, .6); WRITE(S, 'a2', TT(S, 'interviews', .9) - .3, .3); WRITE(S, 'a3', TT(S, 'interviews', .9), .25); }},
 { // 1 question: the grid appears
  html: `${G_CELLS}${H('q0', 130, 150, 84, 'Q.', 'red b')}${H('q1', 230, 160, 60, 'How many islands?')}${H('q2', 130, 260, 52, 'ones are land · zeros are water', 'gry')}`,
  draw(S) { const t = TT(S, 'grid', .05); for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { const e = S.$(`#g${r}${c}`); const at = t + (r * 5 + c) * .05; e.style.opacity = S.on(at) ? 1 : 0; }
    WRITE(S, 'q0', .05, .2); WRITE(S, 'q1', TT(S, 'islands', .4) - .3, .6); WRITE(S, 'q2', TT(S, 'land', .2), .4); }},
 { // 2 example: islands coloured, count 4
  html: `${G_CELLS}${H('ans', 130, 1280, 84, '= 4 islands', 'grn b')}${H('lb', 130, 1190, 50, 'groups of 1s, joined up, down, left, right', 'blk')}`,
  draw(S) { GRID(S, -1, true); const ta = TT(S, 'four', .15) - .2; WRITE(S, 'lb', TT(S, 'Four', .1) - .15, .4); WRITE(S, 'ans', ta, .35); }},
 { // 3 brute force rejected
  html: `${H('bf', 130, 520, 52, 'Brute force: check every cell', 'blk b')}${H('bf2', 130, 590, 52, 'against every other cell', 'blk b')}${H('m1', 130, 690, 56, '1,000 × 1,000 map = <span class="hl">1,000,000</span> cells', 'blk')}${H('m2', 130, 800, 56, '1,000,000 × 1,000,000 = <span class="hl">10¹²</span> checks', 'blk')}${H('rj', 180, 1040, 80, '✗ TOO SLOW', 'red mk')}`,
  draw(S) { WRITE(S, 'bf', .05, .3); WRITE(S, 'bf2', TT(S, 'every', .3) - .1, .4); WRITE(S, 'm1', TT(S, 'thousand', .2) - .1, .5); WRITE(S, 'm2', TT(S, 'trillion', .55) - .1, .5);
    const tr = TT(S, 'rejected', .9) - .1; WRITE(S, 'rj', tr, .18); SHAKE(S, '#rj', tr, 8); }},
 { // 4 scan rule: pointer walks the grid, count + flood fill
  html: `${G_CELLS}${G_PTR}${H('r1', 130, 200, 54, 'Scan. Land not counted yet?', 'blk b')}${H('r2', 130, 290, 54, 'Add one island, then flood fill it.', 'red')}`,
  draw(S) { GRID(S, -1, false); WRITE(S, 'r1', .05, .4); WRITE(S, 'r2', TT(S, 'flood', .4) - .2, .4);
    const k = Math.min(19, Math.floor(S.P(TT(S, 'scan', .2), (S.dur || 6) * .35, x => x) * 20)); const p = S.$('#gptr');
    p.style.left = (gx(k % 5) - 14) + 'px'; p.style.top = (gy(Math.floor(k / 5)) - 14) + 'px'; p.style.opacity = 1; }},
 { // 5 first island: count 1, flood it
  html: `${G_CELLS}${G_CNT}${H('f1', 130, 200, 54, 'Top left is land. Count one.', 'blk b')}${H('f2', 130, 290, 54, 'Flood fill turns the island to water.', 'red')}`,
  draw(S) { GRID(S, -1, false); WRITE(S, 'f1', .05, .4); const t0 = TT(S, 'one', .2); WRITE(S, 'f2', TT(S, 'water', .4) - .2, .4);
    const cnt = S.$('#cnt'); cnt.style.opacity = S.on(t0) ? 1 : 0; cnt.textContent = 'count = 1';
    G_ORDER[0].forEach(([r, c], j) => SINK(S, r, c, t0 + .3 + j * .25)); }},
 { // 6 next islands: count 2, 3, 4
  html: `${G_CELLS}${G_CNT}${H('n1', 130, 200, 54, 'Count it, then sink the island.', 'blk b')}`,
  draw(S) { GRID(S, -1, false); G_ORDER[0].forEach(([r, c]) => SINK(S, r, c, -1)); const cnt = S.$('#cnt'); cnt.style.opacity = 1;
    const steps = [['two', 1], ['three', 2], ['four', 3]]; let n = 1; cnt.textContent = 'count = 1';
    WRITE(S, 'n1', .05, .4);
    steps.forEach(([w, k]) => { const t = TT(S, w, .3); const on = S.on(t); if (on) cnt.textContent = 'count = ' + (k + 1); });
    G_ORDER.slice(1).forEach((cells, k) => { const t = TT(S, ['two', 'three', 'four'][k], .3); cells.forEach(([r, c], j) => SINK(S, r, c, t + .25 + j * .2)); }); }},
 { // 7 total + complexity
  html: `${G_CELLS}${H('tt', 130, 160, 70, 'total = 4 islands', 'grn b')}${H('cx', 130, 290, 46, 'O(rows × cols) time · each cell visited once', 'blk')}
   ${SVG(P('st3', ln(120, 1230, 700, 1222, 53), G_RED, 6))}${H('pn', 130, 1260, 74, 'PATTERN: FLOOD FILL', 'red mk')}`,
  draw(S) { for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) S.$(`#g${r}${c}`).style.opacity = 1; G_ORDER.forEach(cells => cells.forEach(([r, c]) => SINK(S, r, c, -1)));
    WRITE(S, 'tt', .05, .4); WRITE(S, 'cx', TT(S, 'visited', .3) - .2, .5); DRAW(S, 'st3', TT(S, 'once', .6), .3); WRITE(S, 'pn', TT(S, 'columns', .9), .3); }},
 { // 8 CTA
  html: `${SVG(P('nb', rr(250, 520, 580, 250, 61), G_RED, 7) + P('fu', ln(300, 1150, 780, 1146, 62), G_BLUE, 4))}
   ${HC('c1', 400, 80, 'Comment', 'blk b')}${HC('c2', 520, 230, 'NOTES', 'red mk')}${HC('c3', 930, 56, '5 more flood-fill questions')}${HC('c4', 1010, 46, 'straight to your DMs', 'gry')}${HC('c5', 1080, 56, '', 'b')}`,
  draw(S) { S.$('#c5').textContent = 'follow ' + HANDLE; WRITE(S, 'c1', .02, .2); const tn = TT(S, 'NOTES', .15) - .15; WRITE(S, 'c2', tn, .3); DRAW(S, 'nb', tn + .2, .35);
    WRITE(S, 'c3', TT(S, 'five', .5), .5); WRITE(S, 'c4', TT(S, 'questions', .95) - .1, .25); WRITE(S, 'c5', S.dur - 1.2, .3); DRAW(S, 'fu', S.dur - .8, .25); }},
];
