(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="do-gia-may-do"]').forEach(f => {
const M = [1, 5, 10, 20, 50, 100, 200, 300, 500];
const ve = () => { const n = M[$('[data-k=n]', f).value], b = +$('[data-k=f]', f).value; $('[data-o=n]', f).textContent = n; $('[data-o=f]', f).textContent = b;
  const d = n * .95, o = (1000 - n) * b / 100, p = d / (d + o) * 100;
  $('.so', f).innerHTML = 'Tính trung bình: báo đúng ' + so(d) + ' ảnh, báo oan ' + so(o) + ' ảnh. Khi máy nói “giả”, xác suất nó đúng là <b>' + so(p, 0) + '%</b>.';
  $$('.do-gia-luoi i', f).forEach((x, i) => x.classList.toggle('g', i < Math.round(p))); };
$$('input', f).forEach(x => x.addEventListener('input', ve)); ve();
}); })();
