(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="ngu-canh-danh-sach"]').forEach(f => {

const K = JSON.parse($('script', f).textContent), v = n => ($('input[name=ncds-' + n + ']:checked', f) || {}).value;
const ve = () => { const k = K.find(x => (!v('m') || x.model === v('m')) && x.so_don == v('n')); $('.cot', f).innerHTML = cot(['đầu', 'giữa', 'cuối'].map(p => ['Nằm ở ' + p, k[p].dung / k[p].n * 100])); $('.so', f).innerHTML = 'Danh sách dài <b>' + so(k.token, 0) + '</b> token'; };
f.addEventListener('change', ve); ve();
}); })();
