// 第二章 斷奶與拍賣場: a framed spread; left page = story column + margin notes, right page = painting + the price story
const spAuction = spread({
  key: 'auction', title: '第二章　斷奶與拍賣場', images: ['auction'],
  plan(c) {
    // left page: main column and a margin column
    const xm = -0.73, wm = 0.45, xn = -0.235, wn = 0.17;
    const yEnd = flow(c, xm, 0.43, wm, [
      { kicker: '第二章　斷奶與拍賣場' },
      { h1: '第一次被賣' },
      { p: '6 到 8 個月大的時候，小牛斷奶了，體重大約 500 到 600 磅。斷奶前後，公的小牛通常會被去勢，從這時候起，牠就是一頭{{閹牛（steer）|steer}}。' },
      { p: '牧場主人多半在這時把小牛賣掉，常見的地方是{{拍賣場（auction market）|auction}}：小牛一小群一小群被趕進圓形的場子，拍賣員在台上喊價，看台上的買家舉手出價。' },
      { p: '買下牠的是一位{{育成業者（stocker）|stocker}}。他不養母牛，專門買斷奶的小牛放到草地上吃草長肉，等牠們長大一點再轉賣出去。' },
    ]);
    weightChart(c, xm, yEnd - 0.024, 0.62, 0.13, 1);
    let yn = 0.33;
    yn = sideNote(c, xn, yn, wn, '磅', '1 磅約 0.45 公斤。美國的牛都用磅來秤，這本書也照用。');
    yn = sideNote(c, xn, yn, wn, '不一定經過拍賣場', '也有很多小牛不上拍賣場，直接從牧場賣到草場或飼養場。');

    // right page: the auction ring, then how one sale becomes a number
    const xr = 0.075, wr = 0.65;
    c.img('auction', xr, 0.425, wr);                  // 16:9 -> 0.366 tall
    flow(c, xr, 0.425 - (wr * 9) / 16 - 0.014, wr, [
      { cap: '拍賣場：小牛在場子裡繞圈，買家坐在看台上出價。' },
      { h2: '一筆成交，變成一個數字' },
      { p: '美國農業部（USDA）的市場報導員會到各地拍賣場，記下每批牛成交的價格、頭數和體重。這些紀錄每天被收集起來，算成一個數字：{{CME 育肥牛指數（CME Feeder Cattle Index）|fci}}。' },
      { p: '牠現在還用不到它。等牠長大、要被賣進飼養場的那一天，這個數字就會跟期貨市場連在一起。' },
    ]);
    journey(c, 1, '6–8 個月・500–600 磅');
  },
});
