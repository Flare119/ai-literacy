(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="embedding-duong"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), k = $('input', f);
const ve = () => { const d = D[+k.value]; $('output', f).textContent = d[0]; $('.cot', f).innerHTML = [['Cùng nghĩa', d[1]], ['Khác nghĩa', d[2]]].map(([t, v]) => '<div><b>' + t + '</b><i style="width:' + v * 100 + '%"></i><span>' + Math.round(v * 100) + '</span></div>').join(''); };
k.addEventListener('input', ve); ve();
}); })();
