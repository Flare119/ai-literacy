(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="suy-luan-gia"]').forEach(f => {

const k = $('input', f), v = n => $('[data-v=' + n + ']', f);
const ve = () => { const n = +k.value, w = n * .1075, t = n + 200; $('output', f).textContent = so(n); v('nhap').setAttribute('width', w); v('tra').setAttribute('x', 8 + w);
  const cuoi = 8 + w + 21.5, phai = cuoi > 110; v('nhan').setAttribute('x', phai ? cuoi : 8); v('nhan').setAttribute('text-anchor', phai ? 'end' : 'start');
  $('.so', f).innerHTML = 'Viết ' + so(t) + ' token, chờ <b>' + so(t / 50) + '</b> giây' + (n ? ', gấp <b>' + so(t / 200) + '</b> lần' : ''); };
k.addEventListener('input', ve); ve();
}); })();
