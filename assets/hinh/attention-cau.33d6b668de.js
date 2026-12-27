(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="attention-cau"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), b = [...$$('.attention-c button', f)]; let c = D.t.indexOf(' nó');
const ve = () => { const r = D.d[+$('input:checked', f).value][c];
  b.forEach((e, i) => { const v = r[i]; e.setAttribute('aria-pressed', i === c); e.className = v === undefined ? 'sau' : v > 45 ? 'dam' : ''; e.style.background = v === undefined ? '' : 'color-mix(in srgb,var(--p) ' + Math.min(100, v * 1.15) + '%,#fff)'; $('small', e).textContent = v === undefined ? '' : so(Math.round(v)) + '%'; });
  const m = r.indexOf(Math.max(...r)); $('.so', f).innerHTML = 'Chữ “' + D.t[c].trim() + '” nhìn “' + D.t[m].trim() + '” nhiều nhất, <b>' + Math.round(r[m]) + '%</b>'; };
b.forEach((e, i) => e.addEventListener('click', () => { c = i; ve(); })); f.addEventListener('change', ve); ve();
}); })();
