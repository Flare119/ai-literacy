(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="api-nho"]').forEach(f => {
const ve = () => { const v = $('input:checked', f).value; $$('[data-p]', f).forEach(d => { d.hidden = d.dataset.p !== v; }); }; $$('input', f).forEach(x => x.addEventListener('change', ve)); ve();
}); })();
