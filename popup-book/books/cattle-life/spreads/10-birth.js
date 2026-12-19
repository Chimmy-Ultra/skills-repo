// 第一章 出生: the painting runs across both pages; the text sits in the light sky on the left page
const spBirth = spread({
  key: 'birth', title: '第一章　出生', images: ['birth'], frame: false,
  plan(c) {
    c.img('birth', -0.8, 0.5, 1.6);                 // 1600 x 900: exactly the spread's width, 0.9 tall
    band(c, -0.325);
    veil(c, -0.78, 0.48, -0.14, 0.02, 0.5);
    const x = -0.72, w = 0.5;
    const y = flow(c, x, 0.43, w, [
      { kicker: '第一章　出生' },
      { h1: '一頭小牛出生了' },
      { p: '春天的美國大草原上，一頭黑色的安格斯母牛生下了一頭小公牛。這本書會跟著這頭小牛走完一生，看牠在每一站被誰買走，價格又是怎麼決定的。' },
      { p: '小牛剛出生大約 60 到 100 磅（27 到 45 公斤）。牠出生的地方是一座{{母牛繁殖場（cow-calf operation）|cowcalf}}：牧場主人養著一群母牛，每年讓牠們各生一頭小牛，賣的就是這些小牛。' },
    ]);
    sideNote(c, x, y - 0.012, w, '旁註', '母牛懷孕大約 9 個月，生完兩三個月後再配種，牧場主人的目標是每頭母牛每 12 個月生一頭小牛。');
    journey(c, 0, '0 個月・60–100 磅');
  },
});
