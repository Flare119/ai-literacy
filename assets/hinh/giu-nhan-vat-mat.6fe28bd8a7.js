(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="giu-nhan-vat-mat"]').forEach(f => {
const T = { lai: 'Mỗi ảnh là một người mới, dù cùng một lời tả.', mau: 'Có ảnh mẫu, mặt nào cũng quanh quẩn gần ảnh gốc.', noi: 'Mỗi ảnh cách ảnh trước hai lượt sửa nhỏ. Càng về cuối càng dễ xa ảnh gốc.', tu_goc: 'Cũng sửa nhỏ như thế, nhưng lần nào cũng bắt đầu lại từ ảnh gốc nên độ lệch không dồn lên.' };
const ve = () => { const v = $('input:checked', f).value; $$('[data-k]', f).forEach(x => { x.hidden = x.dataset.k !== v; x.style.display = x.hidden ? 'none' : ''; }); $('.so', f).textContent = T[v]; };
$$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
