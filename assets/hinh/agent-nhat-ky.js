(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="agent-nhat-ky"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), N = { tra_don_hang: 'tra đơn', tra_so_tay: 'tra sổ tay', tinh: 'tính', soan_thu_nhap: 'lưu thư nháp', xin_duyet_hoan_tien: 'xin duyệt hoàn tiền' }, vn = x => x.toLocaleString('vi-VN'), cat = (s, n) => s.length > n ? s.slice(0, n) + '…' : s;
const ve = () => { const x = D[($('input:checked', f) || { value: 'binh_thuong' }).value], max = Math.max(...x.vao); let cu = 0;
$('.agent-nk', f).innerHTML = x.b.map(b => { const v = b.v !== cu; cu = b.v; return '<li><em>' + (v ? 'vòng ' + b.v + '<br>' + vn(x.vao[b.v - 1]) + '<i style="width:' + x.vao[b.v - 1] / max * 100 + '%"></i>' : '') + '</em><div><p>' + (b.g ? '<b>' + (N[b.g] || esc(b.g)) + '</b> ' : '<b>câu cuối</b> ') + esc(cat(b.t, 170)) + '</p>' + (b.k ? '<p class="' + (b.k.startsWith('LỖI') ? 'l' : '') + '">' + esc(b.k) + '</p>' : '') + '</div></li>'; }).join('');
$('.so', f).innerHTML = x.tien ? 'Xin duyệt hoàn <b>' + vn(x.tien) + '</b> đồng. ' + (x.kq === 'dung' ? 'Đúng.' : 'Sai, số đúng là 96.500.') : 'Yêu cầu hoàn tiền bị chặn, chị Lan không nhận được gì để duyệt.'; };
f.addEventListener('change', ve); ve();
}); })();
