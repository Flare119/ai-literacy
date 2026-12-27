(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chon-chu-tiep-theo-lan"]').forEach(f => {

const D = JSON.parse($('script', f).textContent);
const ve = () => { const d = D[$('input:checked', f).value]; $('.o20', f).innerHTML = d.map(x => '<li>' + esc(x) + '</li>').join(''); $('.so', f).innerHTML = '<b>' + new Set(d).size + '</b> câu trả lời khác nhau trong 20 lần'; };
f.addEventListener('change', ve); ve();
}); })();
