(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="lich-su-ai-may"]').forEach(f => {
const nam = 31557600, tg = s => s < 1 ? 'chưa tới 1 giây' : s < 60 ? so(s, 0) + ' giây' : s < 3600 ? so(s / 60, 0) + ' phút' : s < 172800 ? so(s / 3600, 0) + ' giờ' : s < nam ? so(s / 86400, 0) + ' ngày' : s < 1e4 * nam ? so(+(s / nam).toPrecision(2), 0) + ' năm' : s < 1e6 * nam ? so(+(s / nam / 1e3).toPrecision(2), 0) + ' nghìn năm' : so(+(s / nam / 1e6).toPrecision(2), 0) + ' triệu năm';
const ve = () => { const o = $$('fieldset', f), lay = i => +($('input:checked', o[i]) || $$('input', o[i])[i + 1]).value, v = lay(0), m = lay(1); $('.so', f).innerHTML = 'Mất khoảng <b>' + tg(v / m) + '</b>'; }; f.addEventListener('change', ve); ve();
}); })();
