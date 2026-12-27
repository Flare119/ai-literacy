(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="quy-trinh-nam-kieu"]').forEach(f => {
const T = JSON.parse($('script', f).textContent); f.addEventListener('change', () => { const v = $('input:checked', f).value; $$('g[data-i]', f).forEach(g => g.toggleAttribute('hidden', g.dataset.i !== v)); $('.so', f).textContent = T[v]; });
}); })();
