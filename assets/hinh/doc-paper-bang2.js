(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="doc-paper-bang2"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), N = { 1: 'Cả hai bản Transformer đều hơn mọi dòng cũ.', 2: 'Bản thường thua cả bốn dòng cũ. Chỉ bản lớn đứng đầu.', 3: 'Bản thường rẻ nhất. Bản lớn đắt hơn ConvS2S và MoE.', 4: 'Cả hai bản đều rẻ hơn hẳn.' };
const ve = () => { const k = +$('input:checked', f).value, san = k === 1 ? 20 : k === 2 ? 35 : 0, m = Math.max(...D.map(d => d[k])) - san;
 $('.doc-paper-b2', f).innerHTML = D.map(d => '<div' + (d[0].startsWith('Trans') ? ' class="t"' : '') + '><b>' + esc(d[0]) + '</b><i style="width:' + (d[k] - san) / m * 100 + '%"></i><span>' + so(d[k], 2) + '</span></div>').join(''); $('.so', f).textContent = N[k]; };
$$('input', f).forEach(i => i.addEventListener('change', ve)); ve();
}); })();
