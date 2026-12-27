(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="attention-tron"]').forEach(f => {

const k = [...$$('input', f)], V = [[1, 0], [0, 1], [.5, .5]], ten = ['Nam', 'áo', 'nó'];
const ve = () => { const e = k.map(x => { $('output', x.closest('label')).textContent = so(x.value).replace('-', '−'); return Math.exp(+x.value); }), s = e.reduce((a, b) => a + b), p = e.map(x => x / s);
  $('.cot', f).innerHTML = p.map((v, i) => '<div><b>' + ten[i] + '</b><i style="width:' + v * 100 + '%"></i><span>' + so(v * 100) + '%</span></div>').join('');
  const r = [0, 1].map(j => p.reduce((a, v, i) => a + v * V[i][j], 0)); $('.so', f).innerHTML = '“nó” sau khi trộn: <b>(' + so(r[0], 2) + '; ' + so(r[1], 2) + ')</b>'; };
f.addEventListener('input', ve); ve();
}); })();
