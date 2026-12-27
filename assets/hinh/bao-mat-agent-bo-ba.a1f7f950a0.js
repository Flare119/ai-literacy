(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="bao-mat-agent-bo-ba"]').forEach(f => {
const ve = () => { const v = {}; $$('input', f).forEach(i => { v[i.dataset.k] = i.checked; $('[data-g=' + i.dataset.k + ']', f).style.opacity = i.checked ? 1 : .15; });
$('.so', f).innerHTML = v.la && v.rieng && v.ra ? '<b>Thông.</b> Danh sách khách ra tới tay người lạ.' : !v.la ? '<b>Đứt.</b> Câu lệnh giả không tới được trợ lý.' : !v.rieng ? '<b>Đứt.</b> ' + (v.ra ? 'Trợ lý bị lừa gửi thư đi, nhưng không có danh sách để gửi.' : 'Không có danh sách, cũng không gửi được gì.') : '<b>Đứt.</b> Trợ lý có đọc danh sách, nhưng không gửi đi đâu được. Nó vẫn có thể tóm tắt sai cho chị Lan.'; };
f.addEventListener('change', ve); ve();
}); })();
