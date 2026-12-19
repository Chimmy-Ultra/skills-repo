// 第四到六章（節錄）: the feedlot as a panorama over the top half, the two futures contracts below it
const spFeedlot = spread({
  key: 'feedlot', title: '第四到六章　飼養場與期貨', images: ['feedlot'], frame: false,
  plan(c) {
    // the lower part of the painting (pens, feed truck), 1600 x 500 px -> 1.6 x 0.5 across the top half
    c.img('feedlot', -0.8, 0.5, 1.6, [0, 430, 1600, 450]);   // 1600 x 450 px -> 1.6 x 0.45
    band(c, 0.05);

    // left page
    const xm = -0.73, wm = 0.66;
    flow(c, xm, 0.015, wm, [
      { kicker: '第四到六章（節錄）' },
      { h1: '走進飼養場，走向期貨', size: 0.04 },
      { p: '12 到 16 個月大，牠被賣進{{飼養場（feedlot）|feedlot}}。牠不再吃草，改吃玉米為主的飼料，四到六個月後長到大約 1,300 磅，這時差不多 18 到 22 個月大。' },
      { p: '牛走進飼養場那天的價格，就是{{育肥牛期貨（Feeder Cattle futures）|gf}}在猜的東西；養肥了、賣給屠宰場那天的價格，則是{{活牛期貨（Live Cattle futures）|le}}在猜的東西。' },
    ]);

    // right page: the two contracts side by side
    const xr = 0.075, wr = 0.65;
    const y = table(c, xr, 0.01, wr, {
      cols: [0.26, 0.37, 0.37],
      head: ['', '育肥牛期貨 Feeder Cattle', '活牛期貨 Live Cattle'],
      rows: [
        ['代號', 'GF', 'LE'],
        ['猜的是', '要進飼養場的牛', '養肥、要屠宰的牛'],
        ['一口合約', '50,000 磅', '40,000 磅'],
        ['大約是幾頭牛', '約 62 頭（每頭 800 磅）', '約 31 頭（每頭 1,300 磅）'],
        ['到期怎麼結', '{{現金結算|cash}}（cash settlement）', '{{實物交割|phys}}（physical delivery）'],
      ],
    });
    c.text({ x: xr, y: y - 0.014, w: wr, size: SZ.note, lh: 1.55, paras: ['育肥牛期貨到期不交牛，用到期前 7 天的 CME 育肥牛指數來結算。'], color: SOFT });
    journey(c, 3, '12–22 個月・800 → 1,300 磅');
  },
});
