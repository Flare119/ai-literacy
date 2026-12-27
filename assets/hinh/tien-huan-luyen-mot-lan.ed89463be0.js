(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tien-huan-luyen-mot-lan"]').forEach(f => {

const M=JSON.parse($('script',f).textContent);
const ve=()=>{const m=M[+$('input:checked',f).value],nam=m.tok*1e12*.75/250/525600,ho=m.mwh*1000/(233*12);
$('.tienhl',f).innerHTML='<p><b>'+so(m.tok,1)+' nghìn tỷ</b>token đã đọc</p><p><b>'+so(Math.round(nam/100)*100,0)+' năm</b>nếu một người đọc hết, không ăn không ngủ</p><p><b>'+so(m.mwh/1000,1)+' triệu kWh</b>điện cho máy tính</p><p><b>'+so(Math.round(ho/10)*10,0)+' hộ</b>gia đình Việt Nam dùng một năm hết ngần ấy điện</p>';
$('.chu',f).textContent=m.n+' Quy đổi: 0,75 chữ tiếng Anh mỗi token, đọc 250 chữ một phút, mỗi hộ 233 kWh một tháng theo EVN năm 2025.'};
f.addEventListener('input',ve);ve();
}); })();
