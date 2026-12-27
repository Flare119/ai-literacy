(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="lam-duoc-gi-cach-giao"]').forEach(f => {
const B = {"qwen2.5:3b":{"dem":[4,6,20],"nhan":[0,1,20]},"qwen3:30b-a3b-instruct-2507":{"dem":[7,11,20],"nhan":[2,14,20]}}; const ve = () => { const [w, m] = $$('input:checked', f).map(x => x.value); $('.cot', f).innerHTML = ['Trả lời ngay', 'Làm từng bước', 'Viết code'].map((t, i) => '<div><b>' + t + '</b><i style="width:' + B[m][w][i] * 5 + '%"></i><span>' + B[m][w][i] + '/20</span></div>').join(''); }; f.addEventListener('change', ve); ve();
}); })();
