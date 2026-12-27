(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="gpu-bo-nho-vua-khong"]').forEach(f => {

const M=JSON.parse($('script',f).textContent),I=$$('.gpu-bo-nho-ban i',f);
const ve=()=>{const r=+$('[name=gpubn-r]:checked',f).value,m=M[+$('[name=gpubn-m]:checked',f).value],p=[m[1],m[2],6],t=p[0]+p[1]+p[2];let c=0;
p.forEach((x,i)=>{const w=Math.max(0,Math.min(x,r-c));I[i].style.width=w/r*100+'%';c+=x});
$('.so',f).innerHTML='Cần <b>'+so(t)+' GB</b>, máy có '+r+' GB. '+(m[1]>=r?'Riêng cái file đã không lọt.':t>r?'Thiếu '+so(t-r)+' GB: máy sẽ phải dời bớt ra ổ cứng và chậm hẳn.':t>r*.85?'Lọt, nhưng sát. Đóng bớt app trước khi chạy.':'Chạy thoải mái.')};
f.addEventListener('input',ve);ve();
}); })();
