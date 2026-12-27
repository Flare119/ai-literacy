(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tu-kiem-thu-bang"]').forEach(f => {

const V=JSON.parse($('script',f).textContent),B=$$('.tu-kiem-thu-o button',f),x=d=>d?'đạt':'trượt';
const ve=i=>{const v=V[i];B.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));$('.tu-kiem-thu-ct',f).innerHTML='<p><b>Đề.</b> '+esc(v[0])+'</p><p><b>Đáp án.</b> '+esc(v[1])+'</p><p><b>Model nhỏ, '+x(v[3])+'.</b> '+esc(v[2])+'</p><p><b>Model lớn, '+x(v[5])+'.</b> '+esc(v[4])+'</p>'};
B.forEach((b,i)=>b.addEventListener('click',()=>ve(i)));ve(9);
}); })();
