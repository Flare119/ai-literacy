(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tu-kiem-thu-khoang"]').forEach(f => {

const r=$$('input',f),o=$$('output',f);
const ve=()=>{const n=+r[0].value,p=r[1].value/100,z=1.96,m=1+z*z/n,c=(p+z*z/(2*n))/m,w=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/m,a=Math.max(0,c-w)*100,b=Math.min(1,c+w)*100;
o[0].textContent=n;o[1].textContent=r[1].value;const i=$('.tu-kiem-thu-k i',f);i.style.left=a+'%';i.style.width=(b-a)+'%';$('.tu-kiem-thu-k b',f).style.left=p*100+'%';
$('.so',f).innerHTML='Đạt '+Math.round(p*n)+' trên '+n+' việc: tỉ lệ thật có thể từ <b>'+Math.round(a)+'%</b> tới <b>'+Math.round(b)+'%</b>.'};
f.addEventListener('input',ve);ve();
}); })();
