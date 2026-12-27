(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="giong-noi-pho"]').forEach(f => {
const T = { song: ['Áp suất không khí', 'Dãy 41.100 con số. Chỉ thấy chỗ to, chỗ nhỏ, chưa thấy chữ nào.'], pho: ['Tần số, dưới thấp trên cao, tới 4.000 Hz', 'Các sọc ngang chồng đều nhau là nguyên âm. Vệt mờ kéo cao là âm gió như “x”, “ch”.'], mel: ['80 dải theo thang mel, tới 8.000 Hz', 'Vùng trầm được giãn ra, vùng cao bị dồn lại. Đây là dạng nhiều model tiếng nói nhận vào.'] };
const ve = () => { const v = $('input:checked', f).value; $$('[data-k]', f).forEach(x => x.toggleAttribute('hidden', x.dataset.k !== v)); $('[data-truc]', f).textContent = T[v][0]; $('.so', f).textContent = T[v][1]; };
$$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
