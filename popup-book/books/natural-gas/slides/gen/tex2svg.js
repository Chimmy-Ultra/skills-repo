const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js'); require('mathjax-full/js/input/tex/AllPackages.js'); const {AllPackages} = require('mathjax-full/js/input/tex/AllPackages.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
const adaptor = liteAdaptor(); RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', {InputJax: new TeX({packages: AllPackages}), OutputJax: new SVG({fontCache: 'local'})});
const items = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = items.map(([tex, px, label]) => {
  const node = doc.convert(tex, {display: false});
  let svg = adaptor.outerHTML(adaptor.firstChild(node));
  const vb = svg.match(/viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"/);
  const w = (+vb[3]) / 1000 * px, h = (+vb[4]) / 1000 * px;
  svg = svg.replace(/ style="[^"]*"/, '').replace(/width="[^"]*"/, `width="${w.toFixed(1)}"`).replace(/height="[^"]*"/, `height="${h.toFixed(1)}"`)
           .replace(/ role="img"/, '').replace(/ focusable="false"/, '').replace(/ xmlns:xlink="[^"]*"/, ' xmlns:xlink="http://www.w3.org/1999/xlink"');
  svg = svg.replace('<svg ', `<svg aria-label="${label.replace(/"/g,'&quot;')}" `);
  return svg;
});
process.stdout.write(JSON.stringify(out));
