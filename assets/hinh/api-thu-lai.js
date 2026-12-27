(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="api-thu-lai"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), max = Math.max(...D.flatMap(x => x.lan)), ve = () => { const v = +$('input:checked', f).value, d = D[v];
$('.api-thu-lai-c', f).innerHTML = d.lan.map(n => '<i style="height:' + n / max * 100 + '%"><u style="flex:' + Math.max(0, n - 10) + (n > 10 ? '' : ';display:none') + '"></u><b style="flex:' + Math.min(10, n) + '"></b></i>').join('');
$('.so', f).innerHTML = (v ? 'Các máy tản ra. ' : 'Cả đám quay lại cùng lúc, giữa hai lần thì máy chủ ngồi không. ') + 'Máy cuối cùng được nhận ở giây <b>' + d.cuoi + '</b>.'; };
$$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
