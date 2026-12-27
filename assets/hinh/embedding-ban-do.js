(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="embedding-ban-do"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), I = [...$$('.embedding-b i', f)];
const ve = () => { const c = +$('input:checked', f).value, r = D[c].g.map((v, i) => [i, v]).filter(x => x[0] !== c).sort((a, b) => b[1] - a[1]), g = r.slice(0, 4).map(x => x[0]);
  I.forEach((e, i) => e.className = i === c ? 'c' : g.includes(i) ? 'g' : '');
  $('.cot', f).innerHTML = [...r.slice(0, 4), r[r.length - 1]].map(([i, v]) => '<div><b>' + esc(D[i].t) + '</b><i style="width:' + v * 100 + '%"></i><span>' + Math.round(v * 100) + '</span></div>').join(''); };
f.addEventListener('change', ve); ve();
}); })();
