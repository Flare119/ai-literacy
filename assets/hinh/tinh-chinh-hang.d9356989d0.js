(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tinh-chinh-hang"]').forEach(f => {

const D=JSON.parse($('script',f).textContent);
const ve=()=>{const k=$('input:checked',f).value,c=$('.cot',f);c.style.setProperty('--cot','64px');c.innerHTML=cot(D.map(x=>['r = '+x.hang,x[k]]));
$('.so',f).innerHTML={nhieu:'Tới r = 4 thì sai số tụt mạnh. Tăng r tiếp, phần được thêm chủ yếu là nhiễu.',sach:'Từ r = 4 trở đi là chép đúng hoàn toàn, chỉ với 512 số thay cho 4.096.',ngau_nhien:'Không có nếp thì hạng thấp vô dụng: r = 4 vẫn sai 88,7%.'}[k]};
f.addEventListener('input',ve);ve();
}); })();
