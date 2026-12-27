(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chi-phi-chong"]').forEach(f => {

const i = $('input', f), ve = () => { const k = +i.value, w = 344 / k, cao = 1700 + 500 * (k - 1), h = t => t / cao * 160; let s = '<path d="M8 172h344" class="net"/>', V = 0;
  for (let n = 0; n < k; n++) { const t = 1700 + 500 * n, g = Math.min(2, w * .15), x = 8 + n * w; V += t;
    s += '<rect x="' + (x + g / 2) + '" y="' + (172 - h(t)) + '" width="' + (w - g) + '" height="' + h(t) + '" style="fill:color-mix(in srgb,var(--p) 26%,#fff)"/><rect x="' + (x + g / 2) + '" y="' + (172 - h(t)) + '" width="' + (w - g) + '" height="' + Math.max(1.5, h(200)) + '" class="p"/>'; }
  s += '<text x="8" y="188">lượt 1</text>' + (k > 1 ? '<text x="352" y="188" text-anchor="end">lượt ' + k + '</text>' : '');
  $('svg', f).innerHTML = s; $('output', f).textContent = k;
  $('.so', f).innerHTML = '<b>' + so(V, 0) + '</b> token gửi đi, trong đó bạn gõ ' + so(200 * k, 0) + '. Tiền cả cuộc: ' + so(Math.round((V * 2 + 300 * k * 10) / 1e6 * 26100 / 10) * 10, 0) + ' đồng'; };
i.addEventListener('input', ve); ve();
}); })();
