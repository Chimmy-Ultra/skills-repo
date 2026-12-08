const SPREADS = [...SP_010_CH01, ...SP_020_CH02, ...SP_030_CH03, ...SP_040_CH04];

// spread k (counting from 1) holds pages 2k−1 and 2k; the HUD page box uses the same numbers (book.json pageJump)
SPREADS.forEach((s, i) => {
  const plan = s.plan;
  s.plan = function (c) { plan.call(this, c); pageNo(c, 2 * i + 1, 2 * i + 2); };
});
