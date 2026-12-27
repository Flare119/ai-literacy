(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="attention-o"]').forEach(f => {

const k = $('input[type=range]', f), g = $('svg', f), c = 7.4;
const ve = () => { const n = 2 ** k.value, viet = $('input[value=viet]', f).checked, x0 = 180 - n * c / 2; let s = '';
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const che = j > i, moi = !viet || i === n - 1; s += '<rect x="' + (x0 + j * c).toFixed(1) + '" y="' + (6 + i * c).toFixed(1) + '" width="6.4" height="6.4" ' + (che ? 'class="net" style="stroke-width:.5;opacity:.4"' : moi ? 'class="p"' : 'class="pn" style="stroke:none"') + '/>'; }
  g.innerHTML = s; $('output', f).textContent = n; $('.so', f).innerHTML = viet ? 'Chỉ tính thêm một hàng: <b>' + n + '</b> ô. Các hàng cũ đã tính xong từ trước.' : 'Bảng có ' + n + ' × ' + n + ' = <b>' + so(n * n) + '</b> ô.'; };
f.addEventListener('input', ve); ve();
}); })();
