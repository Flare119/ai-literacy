(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="bao-mat-agent-dai-chu"]').forEach(f => {
f.addEventListener('change', () => { const m = $('input:checked', f).value === 'm'; $('.bao-mat-agent-dc', f).classList.toggle('m', m); $('.so', f).textContent = m ? 'Bốn câu dính liền. Câu của kẻ lạ nằm cùng chỗ với lời chị Lan.' : 'Biết ai nói câu nào thì biết câu nào đáng nghe.'; });
}); })();
