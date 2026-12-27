(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="rag-recall"]').forEach(f => {
const k = $('input', f), ve = () => { const n = +k.value; let d = 0; $('output', f).textContent = n;
$$('.rag-recall-b>div', f).forEach(r => { const h = +r.dataset.h, co = h > 0 && h <= n; d += co; $$('i', r).forEach(x => x.classList.toggle('trong', +x.dataset.n <= n)); $('span', r).textContent = co ? 'có' : 'không'; });
$('.so', f).innerHTML = 'Recall@' + n + ' = ' + d + '/5 = <b>' + (d / 5).toFixed(1).replace('.', ',') + '</b>. MRR vẫn là 0,567, vì nó xem đoạn đúng đứng hạng mấy, không xem k.'; };
k.addEventListener('input', ve); ve();
}); })();
