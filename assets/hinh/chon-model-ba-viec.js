(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chon-model-ba-viec"]').forEach(f => {

const G = JSON.parse($('script', f).textContent);
const ve = () => { const c = $('input:checked', f).value; $$('.cot', f).forEach(d => d.innerHTML = cot(G.filter(x => x.v === d.dataset.v).map(x => [x.m, x[c]]))); };
f.addEventListener('change', ve); ve();
}); })();
