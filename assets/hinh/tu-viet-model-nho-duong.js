(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tu-viet-model-nho-duong"]').forEach(f => {
const J = JSON.parse($('script', f).textContent), k = $('input', f), X = b => 6 + b / 2000 * 588, Y = m => 214 - (m - 1.4) / 3.5 * 204;
const ve = () => { const j = J[+k.value]; $('output', f).textContent = so(j.b); $('circle', f).setAttribute('cx', X(j.b)); $('circle', f).setAttribute('cy', Y(j.t));
 $('.so', f).innerHTML = 'Mất mát <b>' + so(j.t, 2) + '</b>, ' + so(j.that * 100, 0) + '% số tiếng có trong Truyện Kiều'; $('.tu-viet-model-nho-m', f).textContent = j.chu; };
k.addEventListener('input', ve); ve();
}); })();
