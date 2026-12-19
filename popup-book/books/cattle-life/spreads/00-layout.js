// ======================= 一頭牛的一生：a flat book read on a computer =======================
// The spread is 16:10 (book.json pageW 0.8): x from -0.8 to 0.8, y from -0.5 to 0.5, the spine at x = 0.
// Every spread prints the calf's journey at the bottom of both pages (journey()), and words marked
// {{shown|key}} are glossary terms: a mouse resting on one shows GLOSSARY[key].
const ACC = '#9b3b2a', TEAL = '#2d5f73', SOFT = '#5a4b3d';
const SZ = { body: 0.0218, lh: 1.72, h1: 0.048, kicker: 0.0172, note: 0.0172, cap: 0.0165 };

// the stations of the calf's life, in order (journey bar)
const STATIONS = ['出生', '斷奶・拍賣', '吃草長大', '飼養場', '屠宰場', '變成牛肉'];
const STATIONS_EN = ['birth', 'weaning & auction', 'stocker', 'feedlot', 'packer', 'beef'];
const STATION_X = [-0.64, -0.39, -0.14, 0.14, 0.39, 0.64];
const JOURNEY_Y = -0.378;   // above the screen's hint pill and page dots

// the journey bar: a line through six stations, the ones passed in the accent colour, the current one ringed,
// with its age and weight written above it
function journey(c, cur, detail) {
  const y = JOURNEY_Y, x0 = STATION_X[0], x1 = STATION_X[STATION_X.length - 1];
  c.line([[x0, y], [x1, y]], 'rgba(42,33,25,0.28)', 0.0016);
  c.line([[x0, y], [STATION_X[cur], y]], ACC, 0.0028);
  STATION_X.forEach((x, i) => {
    const r = i === cur ? 0.0105 : 0.0062, n = 28;
    const ring = Array.from({ length: n }, (_, k) => [x + r * Math.cos((2 * Math.PI * k) / n), y + r * Math.sin((2 * Math.PI * k) / n)]);
    c.fill(ring, i <= cur ? ACC : '#efe8d8');
    c.line([...ring, ring[0]], i <= cur ? ACC : 'rgba(42,33,25,0.45)', 0.0014);
    if (i === cur) { const r2 = r + 0.006, rr = Array.from({ length: n + 1 }, (_, k) => [x + r2 * Math.cos((2 * Math.PI * k) / n), y + r2 * Math.sin((2 * Math.PI * k) / n)]); c.line(rr, ACC, 0.0012); }
    c.text({ x, y: y - 0.016, w: 0.24, size: 0.0158, lh: 1.3, align: 'center', paras: [STATIONS[i]], color: i === cur ? ACC : SOFT, weight: i === cur ? 600 : 400 });
    c.text({ x, y: y - 0.037, w: 0.24, size: 0.0128, lh: 1.2, align: 'center', paras: [STATIONS_EN[i]], color: i === cur ? ACC : '#8a7a68' });
  });
  c.text({ x: STATION_X[cur], y: y + 0.042, w: 0.3, size: 0.0158, lh: 1.3, align: 'center', paras: [detail], color: ACC });
}

// a paper band under a painting, for the journey bar
function band(c, yTop) {
  c.fill([[-0.8, yTop], [0.8, yTop], [0.8, -0.5], [-0.8, -0.5]], '#efe8d8');
  c.line([[-0.8, yTop], [0.8, yTop]], 'rgba(42,33,25,0.35)', 0.0012);
}

// text that flows down from y: items { kicker } { h1 } { h2 } { p } { note } { gap }
function flow(c, x, y, w, items) {
  for (const it of items) {
    let r = null;
    if (it.kicker) { r = c.text({ x, y, w, size: SZ.kicker, lh: 1.4, paras: [it.kicker], color: ACC }); if (r) y = r.y0 - 0.008; }
    else if (it.h1) { r = c.text({ x, y, w, size: it.size || SZ.h1, lh: 1.2, paras: [it.h1], color: INK, weight: 600 }); if (r) y = r.y0 - 0.02; }
    else if (it.h2) { y -= 0.006; r = c.text({ x, y, w, size: 0.029, lh: 1.3, paras: [it.h2], color: INK, weight: 600 }); if (r) y = r.y0 - 0.012; }
    else if (it.p) { r = c.text({ x, y, w, size: SZ.body, lh: SZ.lh, paras: [it.p], color: INK }); if (r) y = r.y0 - 0.014; }
    else if (it.cap) { r = c.text({ x: x + w / 2, y, w, size: SZ.cap, lh: 1.45, align: 'center', paras: [it.cap], color: SOFT }); if (r) y = r.y0 - 0.014; }
    else if (it.gap) y -= it.gap;
  }
  return y;
}

// a side note in the margin column: a short rule, a small heading in the accent colour, grey text
function sideNote(c, x, y, w, head, text) {
  c.line([[x, y], [x + 0.05, y]], ACC, 0.0016);
  let r = c.text({ x, y: y - 0.012, w, size: 0.0162, lh: 1.4, paras: [head], color: ACC, weight: 600 });
  r = c.text({ x, y: r.y0 - 0.006, w, size: SZ.note, lh: 1.62, paras: [text], color: SOFT });
  return r.y0 - 0.03;
}

// a soft wash of paper behind text printed on a painting
function veil(c, x0, y0, x1, y1, a = 0.62) {
  c.wash([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], `rgba(243,236,220,${a})`, 0.03);
}

// a ruled table; cols: column widths (fractions of w); the first column holds row labels
function table(c, x, y, w, t) {
  const size = 0.0188, pad = 0.0075, xs = [];
  let acc = 0; t.cols.forEach((f) => { xs.push(x + acc * w); acc += f; });
  const row = (cells, head) => {
    let low = y;
    cells.forEach((txt, i) => {
      const r = c.text({ x: xs[i] + pad, y: y - pad, w: t.cols[i] * w - 2 * pad, size, lh: 1.42, paras: [txt], color: head || i === 0 ? INK : '#3a2f25', weight: head || i === 0 ? 600 : 400 });
      if (r) low = Math.min(low, r.y0);
    });
    return low - pad;
  };
  c.line([[x, y], [x + w, y]], 'rgba(42,33,25,0.8)', 0.0018);
  y = row(t.head, true);
  c.line([[x, y], [x + w, y]], 'rgba(42,33,25,0.6)', 0.0011);
  t.rows.forEach((r, k) => { if (k) c.line([[x, y], [x + w, y]], 'rgba(42,33,25,0.16)', 0.0008); y = row(r, false); });
  c.line([[x, y], [x + w, y]], 'rgba(42,33,25,0.8)', 0.0018);
  return y;
}

// the calf's weight over its life (approximate ranges, sources.md): x = months, y = pounds.
// Each stage is drawn as a box (age range x weight range) joined by a line through the box centres; cur highlights one stage.
const WEIGHT = [
  { name: '出生', m: [0, 0], lb: [60, 100] },
  { name: '斷奶', m: [6, 8], lb: [500, 600] },
  { name: '離開草場', m: [12, 16], lb: [750, 800] },
  { name: '出飼養場', m: [18, 22], lb: [1300, 1300] },
];
function weightChart(c, x, yTop, w, h, cur) {
  const r = c.text({ x, y: yTop, w, size: 0.0175, lh: 1.3, paras: ['一頭肉牛的體重（大約）'], color: INK, weight: 600 });
  const top = r.y0 - 0.02, x0 = x + 0.07, x1 = x + w - 0.02, base = top - h;
  const X = (m) => x0 + (m / 24) * (x1 - x0), Y = (lb) => base + (lb / 1400) * h;
  [500, 1000].forEach((t) => {
    c.line([[x0, Y(t)], [x1, Y(t)]], 'rgba(42,33,25,0.12)', 0.0008);
    c.text({ x: x0 - 0.008, y: Y(t) + 0.009, w: 0.07, size: 0.014, lh: 1.2, align: 'right', paras: [t.toLocaleString('en-US') + ' 磅'], color: SOFT });
  });
  [0, 6, 12, 18, 24].forEach((m) => c.text({ x: X(m), y: base - 0.007, w: 0.08, size: 0.014, lh: 1.2, align: 'center', paras: [m + ' 個月'], color: SOFT }));
  c.line([[x0, base], [x1, base]], 'rgba(42,33,25,0.7)', 0.0013);
  const mid = WEIGHT.map((s) => [X((s.m[0] + s.m[1]) / 2), Y((s.lb[0] + s.lb[1]) / 2)]);
  c.line(mid, 'rgba(155,59,42,0.45)', 0.0022, [0.008, 0.006]);
  WEIGHT.forEach((s, i) => {
    const on = i === cur, bx0 = X(s.m[0]) - 0.005, bx1 = X(s.m[1]) + 0.005, by0 = Y(s.lb[0]) - 0.005, by1 = Y(s.lb[1]) + 0.005;
    c.fill([[bx0, by0], [bx1, by0], [bx1, by1], [bx0, by1]], on ? ACC : 'rgba(155,59,42,0.35)');
    const lx = i === 0 ? bx1 + 0.01 : (bx0 + bx1) / 2, ly = i === 0 ? by1 + 0.03 : by1 + 0.026;
    c.text({ x: lx, y: ly, w: 0.12, size: 0.0148, lh: 1.2, align: i === 0 ? 'left' : 'center', paras: [s.name], color: on ? ACC : SOFT, weight: on ? 600 : 400 });
  });
  return base - 0.03;
}

// one spread of this book
function spread({ key, title, images = [], frame = true, plan }) {
  return {
    key, title, seed: key.length * 7 + 3, frame,
    light: { el: 60, az: -20, sun: '#fff4e2', sunI: 0.6, amb: '#ecebe6', ambI: 0.78 },
    hint: '', sr: title, planImages: images, eqs: [], texts: [],
    plan,
    build() { return { home: false, reset() {}, update() { return false; } }; },
  };
}

// ---------- glossary (a mouse over an underlined word shows its entry) ----------
const GLOSSARY = {
  cowcalf: { t: '母牛繁殖場', en: 'cow-calf operation', src: '中文沒有官方譯名；本書自譯，參考日本農畜產業振興機構（ALIC）的「繁殖農家」', d: '養一群母牛、每年賣小牛的牧場。母牛和小牛主要吃牧草和乾草，很少吃穀物。小牛 6 到 8 個月大斷奶，通常這時就賣掉，這是牛一生的第一站。' },
  steer: { t: '閹牛', en: 'steer', src: '農業部畜產試驗所的用法（例如「乳公閹牛」）', d: '去勢過的公牛。肉牛裡的公小牛通常在斷奶前後去勢，之後一路養到上市體重。' },
  auction: { t: '拍賣場', en: 'auction market / sale barn', src: '一般用語', d: '牛的拍賣市場。賣家把牛送來，牛被趕進場子裡，拍賣員喊價，看台上的買家出價，價高的人買走。' },
  stocker: { t: '育成業者', en: 'stocker / backgrounder', src: '中文沒有官方譯名；本書自譯，參考 ALIC 的「育成農家」', d: '買下剛斷奶的小牛，放在牧草地或冬天的麥田草場上吃草增重，通常養到 12 到 16 個月大，再賣給飼養場。' },
  fci: { t: 'CME 育肥牛指數', en: 'CME Feeder Cattle Index', src: '「育肥牛」是 CME 繁體中文官網對 Feeder Cattle 的譯名；指數本身沒有官方中文名', d: 'CME 用美國農業部（USDA）公布的拍賣成交資料，算出 12 個主要州育肥牛的加權平均價格，每天更新。育肥牛期貨到期時，就用這個指數來結算。' },
  feedlot: { t: '飼養場', en: 'feedlot', src: '聯合國糧農組織 AGROVOC 農業詞庫的中文譯名', d: '把牛養在圍欄裡、由卡車把飼料送到槽邊的地方。牛在屠宰前通常在這裡待四到六個月，吃玉米等穀物快速長肉。' },
  gf: { t: '育肥牛期貨', en: 'Feeder Cattle futures（代號 GF）', src: 'CME 繁體中文官網；鉅亨網也寫「育肥牛」', d: 'CME 的育肥牛期貨。一口 50,000 磅，到期不交牛，用 CME 育肥牛指數現金結算。飼養場可以先買進它，鎖住之後買小牛的成本。' },
  le: { t: '活牛期貨', en: 'Live Cattle futures（代號 LE）', src: 'CME 繁體中文官網；經濟日報也用「活牛期貨」', d: 'CME 的活牛期貨。一口 40,000 磅，到期要交真的活牛。飼養場可以先賣出它，鎖住牛養肥以後的賣價。' },
  cash: { t: '現金結算', en: 'cash settlement', src: '臺灣期貨交易所〈期貨專有名詞〉第 39 條', d: '合約到期時不交貨，照最後的結算價，把買賣雙方的差額用現金付清。' },
  phys: { t: '實物交割', en: 'physical delivery', src: '臺灣期貨交易所〈期貨專有名詞〉第 149 條', d: '合約到期時，賣方要把符合規格的活牛送到交割地點，買方要收牛。實際上大部分交易人會在到期前先平倉。' },
};
