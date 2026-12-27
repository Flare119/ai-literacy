(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="ngu-canh-mat-ban"]').forEach(f => {

const C = JSON.parse($('script', f).textContent), o = $('input', f), ten = i => i ? 'Lượt ' + i : 'Lời dặn';
const ve = () => { const n = +o.value, [dau, tong, ma] = C[n - 1]; $('output', f).textContent = n; let a = '', b = '';
  for (let i = 0; i <= n; i++) i < dau ? b += '<span>' + ten(i) + '</span>' : a += '<span class="' + (i ? i === n ? 'moi' : '' : 'dan') + '">' + ten(i) + '</span>';
  $('.ngu-canh-ban', f).innerHTML = a; $('.ngu-canh-roi', f).innerHTML = b;
  $('.so', f).innerHTML = 'Model đọc <b>' + so(tong, 0) + '</b> token. ' + (dau ? 'Lời dặn đã rơi.' : 'Lời dặn vẫn còn.') + (ma ? ' Hỏi mã đơn hàng, nó đáp: “' + esc(ma) + '”.' : ''); };
o.addEventListener('input', ve); ve();
}); })();
