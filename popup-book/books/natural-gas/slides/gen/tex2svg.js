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
  const k = px / 1000, w = (+vb[3]) * k, h = (+vb[4]) * k;
  const inner = svg.slice(svg.indexOf('>') + 1, svg.lastIndexOf('</svg>'));
  svg = `<svg aria-label="${label.replace(/"/g,'&quot;')}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w.toFixed(1)}" height="${h.toFixed(1)}" viewBox="0 0 ${w.toFixed(1)} ${h.toFixed(1)}"><g transform="scale(${k.toFixed(5)}) translate(${-(+vb[1])},${-(+vb[2])})">${inner}</g></svg>`;
  return svg;
});
process.stdout.write(JSON.stringify(out));
