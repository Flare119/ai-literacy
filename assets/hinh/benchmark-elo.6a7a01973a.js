(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="benchmark-elo"]').forEach(f => {

const r=$('input',f),c=$$('.benchmark-elo i',f);
const ve=()=>{const d=+r.value,p=100/(1+Math.pow(10,-d/400)),n=Math.round(p);$('output',f).textContent=d;c.forEach((x,i)=>x.className=i<n?'d':'');
$('.so',f).innerHTML='Trong 100 lần so, model trên thắng khoảng <b>'+n+'</b> lần, thua '+(100-n)+' lần.'};
r.addEventListener('input',ve);ve();
}); })();
