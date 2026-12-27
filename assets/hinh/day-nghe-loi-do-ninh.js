(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="day-nghe-loi-do-ninh"]').forEach(f => {

const D=JSON.parse($('script',f).textContent),N=30;
const ve=()=>{$('.daynghe',f).innerHTML=D[$('input:checked',f).value].map(r=>'<div><span>'+esc(r[0])+'<b>'+r[1]+' trên '+N+'</b></span><u><i style="width:'+r[1]/N*100+'%"></i></u></div>').join('')};
f.addEventListener('input',ve);ve();
}); })();
