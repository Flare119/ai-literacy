(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="token-ghep"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), k = $('input[type=range]', f);
const ve = () => { const d = D[$('input[name=token-g]:checked', f).value], m = d.buoc.length - 1; k.max = m; const i = Math.min(+k.value, m), a = d.buoc[i], t = d.buoc[i - 1]; $('output', f).textContent = i;
  let moi = -1; if (t) moi = a.findIndex((x, j) => x !== t[j]);
  $('.token-g', f).innerHTML = a.map((x, j) => '<span' + (j === moi ? ' class="m"' : '') + '>' + esc(x.replace(/^ /, '␣').replace(/^<(.*)>$/, '$1')) + '</span>').join('');
  $('.so', f).innerHTML = i ? 'Dùng luật ghép số <b>' + so(d.hang[i - 1]) + '</b> trong 151.387 luật. ' + (i === m ? 'Hết luật áp được, dừng ở ' + a.length + ' token.' : 'Còn ' + a.length + ' mẩu.') : 'Bắt đầu: ' + a.length + ' byte, mỗi byte một mẩu.'; };
f.addEventListener('input', e => { if (e.target.type === 'radio') k.value = 0; ve(); }); ve();
}); })();
