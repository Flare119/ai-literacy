(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="token-cat"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), v = n => $('input[name=' + n + ']:checked', f).value;
const ve = () => { const d = D[v('token-s')][v('token-b')];
  $('.token-c', f).innerHTML = d.map(([t, i]) => '<li>' + esc(t.replace(/^ /, '␣').replace(/^<(.*)>$/, '$1')) + '<small>' + i + '</small></li>').join('');
  $('.so', f).innerHTML = '<b>' + d.length + '</b> token. Câu có ' + D[v('token-s')].s.split(' ').length + ' cụm chữ cách nhau.'; };
f.addEventListener('change', ve); ve();
}); })();
