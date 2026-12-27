(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="embedding-goc"]').forEach(f => {

const k = $('input', f), v = n => $('[data-v=' + n + ']', f), g0 = Math.atan2(4, 3), R = Math.PI / 180;
const s = x => so(Math.abs(x) < .005 ? 0 : x, 2).replace('-', '−'), ng = x => x < -.005 ? '(' + s(x) + ')' : s(x);
const ve = () => { const g = k.value * R, x = 5 * Math.cos(g), y = 5 * Math.sin(g), t = 3 * x + 4 * y;
  $('output', f).textContent = Math.round(Math.abs(g - g0) / R) + ' độ'; v('b').setAttribute('transform', 'translate(180 135) rotate(' + -k.value + ')');
  v('nhan').setAttribute('x', 180 + 27.6 * x); v('nhan').setAttribute('y', 140 - 27.6 * y);
  const p = a => (180 + 38 * Math.cos(a)).toFixed(1) + ' ' + (135 - 38 * Math.sin(a)).toFixed(1); v('cung').setAttribute('d', 'M' + p(g0) + 'A38 38 0 0 ' + (g > g0 ? 0 : 1) + ' ' + p(g));
  $('.so', f).innerHTML = 'cosine = <b>' + s(t / 25) + '</b>'; v('tinh').innerHTML = 'b = (' + s(x) + '; ' + s(y) + ')<br>3 × ' + ng(x) + ' + 4 × ' + ng(y) + ' = ' + s(t) + '<br>' + s(t) + ' / (5 × 5) = ' + s(t / 25); };
k.addEventListener('input', ve); ve();
}); })();
