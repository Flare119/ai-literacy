(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="du-lieu-rieng-tu-che"]').forEach(f => {

const ve = () => { const v = +$('input[name=dlrt]:checked', f).value; let n = 0; $$('.du-lieu-rieng-tu-vb b', f).forEach(b => { const c = v === 2 || (v === 1 && b.dataset.l === 'm'); b.textContent = c ? b.dataset.n : b.dataset.g; b.className = c ? 'che' : ''; n += !c; });
  $('.so', f).innerHTML = '<b>' + n + '</b> chỗ còn chỉ ra người thật' + ['. Gửi bản này là gửi luôn đời tư của hai người.', ': hai cái tên và địa chỉ. Máy tìm theo dạng số nên bỏ sót chữ.', '. Bản này gửi được.'][v]; };
f.addEventListener('change', ve); ve();
}); })();
