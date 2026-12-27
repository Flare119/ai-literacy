(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="may-minh-hay-cloud-hoa-von"]').forEach(f => {

const V = 75, R = 938, W = 40, ve = () => { const x = {}; for (const c of 'tdgn') x[c] = +$('[data-k=' + c + ']', f).value;
  const m = ($('input[name=mhv-g]:checked', f) || { value: 0 }).value, n = Math.round(Math.pow(10, x.n / 25)); for (const c of 'tdg') $('[data-o=' + c + ']', f).textContent = so(x[c], 0); $('[data-o=n]', f).textContent = so(n, 0);
  const giay = x.d / R + x.g / V, gio = n * giay / 3600, dien = giay / 3600 * W / 1000 * 3844 * n * 30, thue = m == 2 ? 522500 : (x.d * .09 + x.g * .3) / 1e6 * 26100 * (m == 1 ? 20 : 1) * n * 30, may = x.t * 1e6 / 48, th = x.t * 1e6 / (thue - dien);
  $('.so', f).innerHTML = gio > 24 ? '<b>Máy chạy không kịp</b>, cần ' + so(gio, 0) + ' giờ mỗi ngày' : thue <= dien ? '<b>Không bao giờ hoà vốn</b>, riêng tiền điện đã đắt hơn' : '<b>' + (th > 24 ? so(th / 12, th > 120 ? 0 : 1) + ' năm' : so(th, 1) + ' tháng') + '</b> thì hoàn lại tiền máy, máy chạy ' + (gio < 1 ? so(Math.max(1, gio * 60), 0) + ' phút' : so(gio, 1) + ' giờ') + ' mỗi ngày';
  const M = Math.max(may + dien, thue), d = (t, v) => '<div><b>' + t + '</b><i style="width:' + v / M * 100 + '%"></i><span>' + (v >= 1e6 ? so(v / 1e6, 1) + ' tr' : so(v / 1000, v < 1e5 ? 1 : 0) + ' ng') + '</span></div>';
  $('.cot', f).innerHTML = d('Tiền máy một tháng', may) + d('Tiền điện một tháng', dien) + d('Tiền thuê một tháng', thue); };
f.addEventListener('input', ve); f.addEventListener('change', ve); ve();
}); })();
