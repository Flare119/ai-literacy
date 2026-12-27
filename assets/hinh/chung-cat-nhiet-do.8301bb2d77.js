(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chung-cat-nhiet-do"]').forEach(f => {

const ve=()=>{const T=+$('input',f).value,w=[5,2,0].map(z=>Math.exp(z/T)),t=w[0]+w[1]+w[2],p=w.map(x=>x/t*100);
$('output',f).textContent=so(T,1);const c=$('.cot',f);c.style.setProperty('--cot','84px');c.innerHTML=cot([['Hỏi món',p[0]],['Đặt chỗ',p[1]],['Khiếu nại',p[2]]]);
$('.so',f).innerHTML=T<2?'Thầy gần như chỉ nói một điều: đây là tin hỏi món.':T<6?'Giờ thấy rõ: còn giống tin đặt chỗ, ít giống khiếu nại.':'Nóng quá thì ba lựa chọn gần bằng nhau, tín hiệu nhạt dần.'};
f.addEventListener('input',ve);ve();
}); })();
