(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tien-huan-luyen-ngay-cat"]').forEach(f => {

const D=JSON.parse($('script',f).textContent);
const ve=()=>{const [m,c]=$$('input:checked',f).map(i=>i.value),r=D.filter(x=>x.m===m&&x.c===c);
$('.tienhl-c',f).innerHTML=r.map(x=>'<div>'+'<i class="d"></i>'.repeat(x.d)+'<i class="k"></i>'.repeat(x.k)+'<i class="s"></i>'.repeat(x.s)+'<span>'+x.n+'</span></div>').join('');
const T=k=>r.reduce((a,x)=>a+x[k],0);$('.so',f).innerHTML='Trong 60 lần hỏi: đúng <b>'+T('d')+'</b>, sai <b>'+T('s')+'</b>, không đưa ra tên <b>'+T('k')+'</b>.'};
f.addEventListener('input',ve);ve();
}); })();
