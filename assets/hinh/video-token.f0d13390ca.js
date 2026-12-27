(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="video-token"]').forEach(f => {
const ve = () => { const [r, c] = $('input[type=radio]:checked', f).value.split('x').map(Number), g = +$('input[type=range]', f).value, k = 1 + g * 24 / 4, n = Math.floor(r / 16) * Math.floor(c / 16) * k, t = n / 4096;
  $('output', f).textContent = g; $('.so', f).innerHTML = so(g * 24 + 1, 0) + ' khung hình, nén còn ' + so(k, 0) + ', thành <b>' + so(n, 0) + '</b> token.'; $('[data-a]', f).textContent = so(t, 0) + ' lần'; $('[data-b]', f).textContent = so(t * t, 0) + ' lần'; };
$$('input', f).forEach(x => x.addEventListener('input', ve)); ve();
}); })();
