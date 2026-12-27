(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="ai-la-gi-num"]').forEach(f => {
const D = [[2,20],[4,31],[5,33],[7,46],[10,58]], [A, B] = $$('input', f), o = $$('output', f), nut = $$('button', f); let lan = 0;
const X = k => 30 + k * 50, Y = t => 250 - t * 2, sai = (a, b) => D.reduce((s, [k, t]) => s + (a + b * k - t) ** 2, 0), lech = (a, b) => D.reduce((s, [k, t]) => s + Math.abs(a + b * k - t), 0) / D.length;
const ve = () => { const a = +A.value, b = +B.value; o[0].textContent = so(a); o[1].textContent = so(b);
 $('svg', f).innerHTML = '<line x1="30" y1="250" x2="630" y2="250" stroke="var(--vach)" stroke-width="2"/><line x1="' + X(0) + '" y1="' + Y(a) + '" x2="' + X(12) + '" y2="' + Y(a + 12 * b) + '" stroke="var(--p)" stroke-width="4"/>' + D.map(([k, t]) => '<line x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y(t) + '" y2="' + Y(a + b * k) + '" stroke="currentColor" stroke-dasharray="4 4" stroke-width="2"/><circle cx="' + X(k) + '" cy="' + Y(t) + '" r="8" fill="currentColor"/>').join('');
 $('.so', f).innerHTML = 'Lệch trung bình <b>' + so(lech(a, b)) + '</b> nghìn mỗi chuyến' + (lan ? ', máy đã vặn ' + lan + ' lần' : ''); };
const van = () => { const a = +A.value, b = +B.value; let m = [sai(a, b), a, b]; for (const da of [-1, 0, 1]) for (const db of [-.5, 0, .5]) { const x = a + da, y = b + db; if (x < 0 || x > 30 || y < 0 || y > 12) continue; const s = sai(x, y); if (s < m[0]) m = [s, x, y]; } if (m[1] === a && m[2] === b) return false; A.value = m[1]; B.value = m[2]; lan++; return true; };
f.addEventListener('input', () => { lan = 0; ve(); }); nut[0].onclick = () => { van(); ve(); }; nut[1].onclick = () => { while (van()); ve(); }; nut[2].onclick = () => { A.value = 0; B.value = 10; lan = 0; ve(); }; ve();
}); })();
