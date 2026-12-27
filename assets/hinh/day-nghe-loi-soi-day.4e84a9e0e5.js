(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="day-nghe-loi-soi-day"]').forEach(f => {

const ve=()=>{const b=+$('input',f).value,p=[.5,.3,.2],w=p.map((x,i)=>x*Math.exp(i/b)),t=w.reduce((a,x)=>a+x,0),q=w.map(x=>x/t);
$('output',f).textContent=so(b,1);const c=$('.cot',f);c.style.setProperty('--cot','70px');c.innerHTML=cot(q.map((x,i)=>['Điểm '+i,x*100]));
const kl=q.reduce((a,x,i)=>a+x*Math.log(x/p[i]),0);$('.so',f).innerHTML='Điểm trung bình <b>'+so(q[1]+2*q[2],2)+'</b>, độ lệch KL so với bản mốc <b>'+so(kl,2)+'</b>.'};
f.addEventListener('input',ve);ve();
}); })();
