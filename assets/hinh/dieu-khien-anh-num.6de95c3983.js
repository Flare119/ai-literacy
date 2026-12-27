(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="dieu-khien-anh-num"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), r = $('input[type=range]', f), dau = { cfg: 1, buoc: 5, de: 4 };
const ve = () => { const v = $('input[type=radio]:checked', f).value, b = D[v], i = +r.value; $('[data-t]', f).textContent = b.ten; $('output', f).textContent = b.m[i][0]; $('.so', f).textContent = b.m[i][1]; $$('.dieu-khien-anh-k img', f).forEach(x => { x.hidden = x.dataset.k !== v + i; }); $('.dieu-khien-anh-l', f).innerHTML = b.nhan.map(t => '<span>' + esc(t) + '</span>').join(''); };
const doi = () => { const v = $('input[type=radio]:checked', f).value; r.max = D[v].m.length - 1; r.value = dau[v]; ve(); };
r.addEventListener('input', ve); $$('input[type=radio]', f).forEach(x => x.addEventListener('change', doi)); doi();
}); })();
