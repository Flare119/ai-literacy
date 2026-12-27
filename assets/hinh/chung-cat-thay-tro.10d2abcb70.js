(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chung-cat-thay-tro"]').forEach(f => {

const D=JSON.parse($('script',f).textContent);
const ve=()=>{const d=D[$('input:checked',f).value],c=$('.cot',f);c.style.setProperty('--cot','118px');
c.innerHTML=cot([['Nhãn đúng',d.cung[0]],['Chữ của thầy',d.chu_thay[0]],['Bảng của thầy',d.mem[0]],['Bản thân thầy',d.thay[0]]]);
$('.so',f).innerHTML='Học bảng của thầy hơn học nhãn đúng ở <b>'+d.mem_hon_cung+'</b> trên 30 lần làm lại.'};
f.addEventListener('input',ve);ve();
}); })();
