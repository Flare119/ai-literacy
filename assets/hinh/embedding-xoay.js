(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="embedding-xoay"]').forEach(f => {

const D = [["xe hơi",60,-34],["ô tô",82,-14],["mẹ",-62,-44],["quả chuối",-18,74]], k = $('input', f), c = [...$$('circle', f)], t = [...$$('[data-v=ten]', f)], n = $('[data-v=noi]', f);
const s = x => so(x, 0).replace('-', '−');
const ve = () => { const g = k.value * Math.PI / 180, P = D.map(([, x, y]) => [x * Math.cos(g) + y * Math.sin(g), y * Math.cos(g) - x * Math.sin(g)]); $('output', f).textContent = k.value + ' độ';
  P.forEach(([x, y], i) => { c[i].setAttribute('cx', 180 + x); c[i].setAttribute('cy', 125 + y); const l = x < 0; t[i].setAttribute('x', 180 + x + (l ? -11 : 11)); t[i].setAttribute('y', 125 + y + (i === 0 ? -4 : i === 1 ? 12 : 5)); t[i].setAttribute('text-anchor', l ? 'end' : 'start'); });
  n.innerHTML = '<path d="M' + P[0].map((v, i) => v + [180, 125][i]).join(' ') + 'L' + P[1].map((v, i) => v + [180, 125][i]).join(' ') + 'M' + P[0].map((v, i) => v + [180, 125][i]).join(' ') + 'L' + P[3].map((v, i) => v + [180, 125][i]).join(' ') + '" class="net" style="stroke-dasharray:3 5"/>';
  const xa = (a, b) => Math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1]); $('.so', f).innerHTML = '“xe hơi” ghi là <b>(' + s(P[0][0]) + '; ' + s(-P[0][1]) + ')</b><br>Tới “ô tô” cách ' + s(xa(0, 1)) + ', tới “quả chuối” cách ' + s(xa(0, 3)); };
k.addEventListener('input', ve); ve();
}); })();
