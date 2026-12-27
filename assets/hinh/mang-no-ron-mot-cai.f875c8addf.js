(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="mang-no-ron-mot-cai"]').forEach(f => {

const am = v => String(v).replace('-', '−');
const ve = () => {
  const x = [...$$('[data-x]', f)].map(e => +e.checked).concat(1), w = [...$$('[data-w]', f)].map(e => { $('output', e.closest('label')).textContent = am(e.value); return +e.value; });
  const s = x.reduce((a, v, i) => a + v * w[i], 0), r = Math.max(0, s);
  $('.so', f).innerHTML = 'Tổng: ' + x.map((v, i) => i < 3 ? v + ' × ' + (w[i] < 0 ? '(' + am(w[i]) + ')' : w[i]) : (w[3] < 0 ? '(' + am(w[3]) + ')' : w[3])).join(' + ') + ' = ' + am(s) + '. Cho ra <b>' + r + '</b>. ' + (r ? 'Tín hiệu đi tiếp: đi ăn.' : 'Tổng không dương nên bị chặn về 0: ở nhà.');
};
f.addEventListener('input', ve); ve();
}); })();
