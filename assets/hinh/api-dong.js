(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="api-dong"]').forEach(f => {
const d = JSON.parse($('script', f).textContent), k = $('input', f), cuoi = d[d.length - 1][0], ve = () => { const t = +k.value; $('output', f).textContent = t.toFixed(1).replace('.', ',');
const a = d.filter(x => x[0] <= t).map(x => x[1]).join(''); $('.api-dong-a', f).textContent = a || '…'; $('.api-dong-b', f).textContent = t >= cuoi ? a : '…'; };
k.addEventListener('input', ve); ve();
}); })();
