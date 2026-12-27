(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="suy-luan-nhap"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), v = n => +($('input[name=' + n + ']:checked', f)?.value ?? 0);
const ve = () => { const [a, b] = D[v('suy-luan-m')][v('suy-luan-b')]; $('.cot', f).innerHTML = [['Trả lời ngay', a], ['Viết nháp', b]].map(([t, x]) => '<div><b>' + t + '</b><i style="width:' + x[0] * 10 + '%"></i><span>' + x[0] + '/10</span></div>').join('');
  $('.so', f).innerHTML = 'Trung bình viết ra <b>' + a[1] + '</b> token khi trả lời ngay, <b>' + b[1] + '</b> token khi có nháp'; };
f.addEventListener('change', ve); ve();
}); })();
