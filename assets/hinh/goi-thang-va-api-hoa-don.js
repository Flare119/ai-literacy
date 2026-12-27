(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="goi-thang-va-api-hoa-don"]').forEach(f => {

const G = [[0.1, 0.5], [2, 10], [8, 40]], P = 522500;
const ve = () => { const g = G[$('input[name=gt-m]:checked', f).value], n = +$('[data-k=n]', f).value, d = +$('[data-k=d]', f).value;
  $('[data-o=n]', f).textContent = so(n, 0); $('[data-o=d]', f).textContent = so(d, 0);
  const a = n * 30 * d / 1e6 * g[0] * 26100, b = n * 30 * 43 / 1e6 * g[1] * 26100, t = a + b;
  $('.so', f).innerHTML = '<b>' + so(Math.round(t / 100) * 100, 0) + ' đồng</b> một tháng, ' + (t < P ? 'rẻ hơn' : 'đắt hơn') + ' một gói Plus';
  $('.cot', f).innerHTML = cot([['Phần đọc vào', a / t * 100], ['Phần viết ra', b / t * 100]]); };
f.addEventListener('input', ve); f.addEventListener('change', ve); ve();
}); })();
