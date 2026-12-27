(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="rag-diem"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), ve = () => { const d = D[$('input[name=rag-diem-q]:checked', f).value], c = $('input[name=rag-diem-c]:checked', f).value, L = d[c], max = c === 'nghia' ? 1 : Math.max(...L.map(x => x[1])) || 1, h = L.findIndex(x => x[0] === d.dung);
$('.cot', f).innerHTML = L.map(([t, s]) => '<div><b style="font-weight:' + (t === d.dung ? 700 : 400) + '">' + esc(t) + '</b><i style="width:' + s / max * 100 + '%;opacity:' + (t === d.dung ? 1 : .35) + '"></i><span>' + s.toLocaleString('vi-VN', { minimumFractionDigits: 2, maximumFractionDigits: c === 'nghia' ? 3 : 2 }) + '</span></div>').join('');
$('.so', f).innerHTML = !d.dung ? 'Sổ tay không có đoạn nào nói chuyện này. Bộ tìm vẫn xếp hạng đủ.' : h < 0 ? 'Đoạn đúng (' + esc(d.dung) + ') <b>không lọt</b> sáu hạng đầu.' : 'Đoạn đúng (' + esc(d.dung) + ') đứng hạng <b>' + (h + 1) + '</b>.'; };
$$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
