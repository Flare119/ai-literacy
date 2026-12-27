(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="hoc-tu-sai-so-van-num"]').forEach(f => {

const X=[1,2,3,4,5],Y=[14,22,34,40,53],px=v=>30+v*110,py=v=>240-v*2.2;let w=2,buoc=0;
const ve=()=>{let g='<path d="M30 10V240H620" fill="none" stroke="#8b949e"/>';
X.forEach((x,i)=>{g+='<path d="M'+px(x)+' '+py(Y[i])+'V'+py(w*x)+'" stroke="var(--p)" stroke-width="3" stroke-opacity=".45"/>'});
const cuoi=Math.min(5.3,105/Math.max(w,.01));g+='<path d="M30 240L'+px(cuoi)+' '+py(w*cuoi)+'" stroke="var(--p)" stroke-width="3"/>';
X.forEach((x,i)=>{g+='<circle cx="'+px(x)+'" cy="'+py(Y[i])+'" r="8" fill="currentColor"/>'});$('svg',f).innerHTML=g;
$('output',f).textContent=so(w,1);$('input',f).value=w;
const e=X.reduce((a,x,i)=>a+Math.abs(w*x-Y[i]),0)/5;$('.so',f).innerHTML='Mỗi chuyến đoán lệch trung bình <b>'+so(e,1)+'</b> nghìn đồng'+(buoc?', sau '+buoc+' bước':'')+'.'};
const mot=()=>{w-=.01*2*X.reduce((a,x,i)=>a+x*(w*x-Y[i]),0)/5;buoc++};
$('input',f).addEventListener('input',e=>{w=+e.target.value;buoc=0;ve()});
$$('button',f).forEach(b=>b.addEventListener('click',()=>{const n=+b.dataset.n;if(!n){w=2;buoc=0}for(let i=0;i<n;i++)mot();ve()}));ve();
}); })();
