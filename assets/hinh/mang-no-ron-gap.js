(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="mang-no-ron-gap"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), o = [...$$('.mang-no-ron-o i', f)];
const dung = i => ((i % 20) < 10) === (Math.floor(i / 20) < 10);
const ve = () => { const v = $('input:checked', f).value, d = D[v]; o.forEach((e, i) => e.classList.toggle('c', d ? d.o[i] === '1' : dung(i)));
  $('.so', f).innerHTML = d ? 'Đúng <b>' + so(Math.round(d.thi)) + '%</b> số điểm chưa thấy' : 'Đi khi đúng một người muốn'; };
f.addEventListener('change', ve); ve();
}); })();
