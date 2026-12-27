(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="ve-tu-nhieu-khu"]').forEach(f => {
const L = i => i === 0 ? 'Chỉ có hạt nhiễu, chưa có hình nào nấp trong đó.' : i < 4 ? 'Mảng màu lớn và chỗ đứng của hình hiện ra trước.' : i < 8 ? 'Dáng hình rõ dần, viền còn lem.' : i < 10 ? 'Chỉ còn sửa viền và quét sạch hạt nhiễu.' : 'Xong.';
const ve = () => { const i = +$('input[type=range]', f).value, k = $('input[type=radio]:checked', f).value; $('output', f).textContent = i * 5; $$('.ve-tu-nhieu-k img', f).forEach(x => { x.hidden = x.dataset.k !== k + i; }); $('.so', f).textContent = k === 'x' ? L(i) : i === 0 ? 'Đoán một phát từ nhiễu thuần thì chỉ ra một đám lem nhem.' : i < 5 ? 'Đoán đã thấy hình, nhưng viền nhoè và chỗ đứng chưa chắc.' : 'Bớt nhiễu càng nhiều, lời đoán càng sát ảnh cuối.'; };
$$('input', f).forEach(x => x.addEventListener('input', ve)); ve();
}); })();
