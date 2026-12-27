(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="agi-ngoai-suy"]').forEach(f => {
const ve = () => { const s = +($('input:checked', f) || $('input', f)).value, g = +$('.keo input', f).value, n = Math.log2(1e4 / s); $('output', f).textContent = so(g); $('.so', f).innerHTML = 'Cần gấp đôi <b>' + so(n) + '</b> lần, tức khoảng <b>' + so(n * g, 0) + '</b> tháng'; }; f.addEventListener('input', ve); ve();
}); })();
