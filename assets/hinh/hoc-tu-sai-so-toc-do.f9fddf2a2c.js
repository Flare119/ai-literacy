(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="hoc-tu-sai-so-toc-do"]').forEach(f => {

const D=JSON.parse($('script',f).textContent),py=v=>150-v*4.2;
const ve=()=>{const k=$('input:checked',f).value,d=D[k].slice(0,11),p=d.map((x,i)=>[20+i*60,py(x[0])]);
$('svg',f).style.overflow='hidden';
$('svg',f).innerHTML='<path d="M0 '+py(10.636)+'H640" stroke="#8b949e" stroke-width="2" stroke-dasharray="6 6"/><path d="M'+p.map(x=>x.join(' ')).join('L')+'" fill="none" stroke="var(--p)" stroke-width="2"/>'+p.map(x=>'<circle cx="'+x[0]+'" cy="'+x[1]+'" r="7" fill="var(--p)"/>').join('');
$('.so',f).innerHTML={'0.001':'Đi đúng hướng nhưng rùa bò. Sau 10 bước núm mới tới <b>'+so(D[k][10][0],1)+'</b>.','0.01':'Sau 10 bước núm ở <b>'+so(D[k][10][0],1)+'</b>, gần tới nơi.','0.1':'Bước nào cũng nhảy quá đích, lần sau xa hơn lần trước. Sau 10 bước núm ở <b>'+so(D[k][10][0],1)+'</b>.'}[k]};
f.addEventListener('input',ve);ve();
}); })();
