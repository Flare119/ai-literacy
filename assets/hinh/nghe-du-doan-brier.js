(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="nghe-du-doan-brier"]').forEach(f => {

const ve=()=>{const p=+$('input',f).value/100,a=(1-p)*(1-p),b=p*p;
$('output',f).textContent=so(p*100,0)+'%';
$('.cot',f).innerHTML=[['Nếu xảy ra',a],['Nếu không xảy ra',b]].map(x=>'<div><b>'+x[0]+'</b><i style="width:'+(x[1]*100)+'%"></i><span>'+so(x[1],2)+'</span></div>').join('');
$('.so',f).innerHTML='Nói '+so(p*100,0)+'%: xảy ra thì bị phạt <b>'+so(a,2)+'</b>, không xảy ra thì bị phạt <b>'+so(b,2)+'</b>.'};
f.addEventListener('input',ve);ve();
}); })();
