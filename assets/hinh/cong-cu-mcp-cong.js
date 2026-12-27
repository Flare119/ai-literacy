(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="cong-cu-mcp-cong"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), ve = () => { const c = D[$('input:checked', f).value], n = c[1];
$$('.cong-cu-mcp-cong-b li', f).forEach((l, i) => { l.className = i < n ? '' : i > n ? 'chua' : n === 4 ? 'xong' : 'dung'; $('b', l).textContent = i < n ? 'qua' : i > n ? 'chưa tới' : n === 4 ? 'xong' : n === 3 ? 'đứng chờ' : 'dừng ở đây'; });
$('.so', f).textContent = 'Lúc đó còn hoàn được ' + so(c[3]) + ' đồng. ' + c[2]; };
$$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
