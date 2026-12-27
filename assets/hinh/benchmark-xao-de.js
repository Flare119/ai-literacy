(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="benchmark-xao-de"]').forEach(f => {

const D=JSON.parse($('script',f).textContent),r=$('input',f),n=D.map(x=>x.split('1').length-1);
const ve=()=>{const k=+r.value-1;$('output',f).textContent=k+1;$('.benchmark-o',f).innerHTML=[...D[k]].map(c=>'<i'+(c==='1'?' class="d"':'')+'></i>').join('');
$('.so',f).innerHTML='Đúng <b>'+n[k]+'</b> trên 40, tức '+so(n[k]/40*100)+'%. Qua 20 cách xếp, điểm chạy từ '+Math.min(...n)+' tới '+Math.max(...n)+'.'};
r.addEventListener('input',ve);ve();
}); })();
