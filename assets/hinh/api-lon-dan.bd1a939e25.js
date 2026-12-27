(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="api-lon-dan"]').forEach(f => {
const k = $('input', f), ve = () => { const n = +k.value, max = (n - 1) * 250 + 50; $('output', f).textContent = n;
$('.api-lon-dan-cot', f).innerHTML = Array.from({ length: n }, (_, i) => '<i style="height:' + (i * 250 + 50) / max * 100 + '%"><u style="flex:' + i * 250 + '"></u><b style="flex:50"></b></i>').join('');
const tong = 50 * n + 250 * n * (n - 1) / 2, vn = x => x.toLocaleString('vi-VN');
$('.so', f).innerHTML = 'Lượt cuối gửi <b>' + vn(max) + '</b> token. Cả cuộc máy đọc <b>' + vn(tong) + '</b> token, bạn chỉ gõ ' + vn(50 * n) + '.'; };
k.addEventListener('input', ve); ve();
}); })();
