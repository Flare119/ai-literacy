(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="cong-cu-mcp-noi-day"]').forEach(f => {
const k = $$('input', f), h = $$('h4', f), s = $$('svg', f), y = (i, n) => 105 + (i - (n - 1) / 2) * Math.min(38, 190 / n), ve = () => { const m = +k[0].value, n = +k[1].value; $('.cong-cu-mcp-m', f).textContent = m; $('.cong-cu-mcp-n', f).textContent = n;
const A = Array.from({ length: m }, (_, i) => y(i, m)), B = Array.from({ length: n }, (_, i) => y(i, n)), nut = A.map(a => '<circle cx="20" cy="' + a + '" r="8"/>').join('') + B.map(b => '<rect x="273" y="' + (b - 4) + '" width="14" height="8"/>').join(''), d = (a, b, c, e) => '<line x1="' + a + '" y1="' + b + '" x2="' + c + '" y2="' + e + '"/>';
s[0].innerHTML = A.flatMap(a => B.map(b => d(20, a, 280, b))).join('') + nut; s[1].innerHTML = A.map(a => d(20, a, 150, a)).join('') + B.map(b => d(150, b, 280, b)).join('') + '<rect x="146" y="5" width="8" height="200"/>' + nut;
h[0].textContent = 'Nối riêng từng cặp: ' + m + ' × ' + n + ' = ' + m * n; h[1].textContent = 'Có chuẩn chung: ' + m + ' + ' + n + ' = ' + (m + n); };
k.forEach(x => x.addEventListener('input', ve)); ve();
}); })();
