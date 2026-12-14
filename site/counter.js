// Visit counter (GoatCounter: no cookies, no personal data, public dashboard optional).
// Counts only on the main GitHub Pages site: not on local copies, the kit, or the review mirror (served under /atlas/).
(function () {
  var CODE = 'ownatlas'; // GoatCounter site code: https://ownatlas.goatcounter.com
  var h = location.hostname, p = location.pathname;
  if (!/\.github\.io$/.test(h) || p.split('/')[1] === 'atlas') return;
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + CODE + '.goatcounter.com/count');
  document.head.appendChild(s);
})();
