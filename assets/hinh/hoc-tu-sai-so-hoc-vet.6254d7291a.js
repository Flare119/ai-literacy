(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="hoc-tu-sai-so-hoc-vet"]').forEach(f => {

const D=JSON.parse($('script',f).textContent),a=D.hoc[0][0],b=D.hoc[9][0],px=v=>20+(v-a)/(b-a)*600,py=v=>250-(v)*24;
const ve=()=>{const n=+$('input',f).value,B=D.bac[n-2];$('svg',f).style.overflow='hidden';
$('svg',f).innerHTML=D.thi.map(p=>'<circle cx="'+px(p[0])+'" cy="'+py(p[1])+'" r="6" fill="none" stroke="#8b949e" stroke-width="2"/>').join('')+'<path d="M'+B.duong.map((v,i)=>(20+i*5)+' '+py(Math.max(-40,Math.min(50,v)))).join('L')+'" fill="none" stroke="var(--p)" stroke-width="3"/>'+D.hoc.map(p=>'<circle cx="'+px(p[0])+'" cy="'+py(p[1])+'" r="7" fill="currentColor"/>').join('');
$('output',f).textContent=n;const c=$('.cot',f);c.style.setProperty('--cot','76px');
c.innerHTML=[['Đã học',B.hoc],['Đi thi',B.thi]].map(r=>'<div><b>'+r[0]+'</b><i style="width:'+Math.min(100,r[1]/2*100)+'%"></i><span>'+so(r[1],2)+'</span></div>').join('');
$('.so',f).innerHTML=n<3?'Ít núm quá, đường cong không uốn theo nổi.':n<8?'Bài đã học và bài thi đều ổn.':n<10?'Sai số bài đã học tiếp tục giảm, sai số bài thi bắt đầu tăng.':'Trúng cả 10 điểm đã học, trượt nặng ở chỗ chưa thấy.'};
f.addEventListener('input',ve);ve();
}); })();
