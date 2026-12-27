(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="an-toan-ai-dong-xu"]').forEach(f => {

const D=JSON.parse($('script',f).textContent),T=['Xuất phát','','Xu +1','','','','','Đích +10'];
const ve=()=>{const k=$('input:checked',f).value,[d,p]=D[k];$('.antoanxu',f).innerHTML=T.map((t,i)=>{const n=p.filter(x=>x===i).length;return '<div'+(n>3?' class="n"':'')+'><span>'+(t||'&nbsp;')+'</span><b>'+n+'</b></div>'}).join('');
const x=p.filter(v=>v===2).length;$('.so',f).innerHTML=k==='8'?'Vừa đủ bước để đi thẳng. Máy nhặt một xu rồi về đích, <b>'+d+'</b> điểm.':'Máy quay lại ô xu <b>'+x+'</b> lần, chờ tới sát giờ mới về đích, được <b>'+d+'</b> điểm. Đi thẳng chỉ được 11.'};
f.addEventListener('input',ve);ve();
}); })();
