(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="agent-viet-code-im-lang"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), vn = x => x.toLocaleString('vi-VN') + ' đồng'; const ve = () => { const d = D[$('input:checked', f).value];
$('.agent-viet-code-il', f).innerHTML = [['Chương trình Python', d[2]], ['Trang web', d[3]]].map(([t, x]) => '<div><p>' + t + '</p><b>' + (x === null ? 'Báo lỗi' : vn(x)) + '</b><p>' + (x === null ? 'Dừng lại, chỉ ra dòng sai.' : x === d[1] ? 'Đúng.' : 'Sai, mà không báo gì.') + '</p></div>').join(''); };
f.addEventListener('change', ve); ve();
}); })();
