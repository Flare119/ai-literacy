(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="luat-ban-quyen-nhan"]').forEach(f => {

const v = n => $('input[name="lbq-' + n + '"]:checked', f).value;
const ve = () => {
  const a = v('ai'), n = v('noi'), g = v('gi'); let t, l;
  if (a === 'rieng') { t = 'Luật không buộc'; l = 'Nghĩa vụ này đặt lên bên triển khai, và luật loại trường hợp dùng cá nhân, phi thương mại ra khỏi định nghĩa đó.' + (g === 'nguoi' ? ' Nhưng vẫn phải được người trong ảnh đồng ý, và cấm dùng để lừa.' : g === 'nham' ? ' Vẫn nên ghi, vì người xem không biết đâu là thật.' : ''); }
  else if (n === 'trong') { t = 'Không phải gắn'; l = 'Nội dung chỉ dùng nội bộ, không đưa ra công cộng, được miễn.'; }
  else if (g === 'nguoi') { t = 'Phải gắn nhãn'; l = 'Người xem phải thấy nhãn trước hoặc ngay lúc gặp nội dung.'; }
  else if (g === 'nham') { t = 'Phải thông báo rõ'; l = 'Nội dung có khả năng gây nhầm lẫn về sự kiện, nhân vật hoặc nguồn gốc thì phải nói cho người xem biết.'; }
  else if (g === 'ro') { t = 'Thường không phải'; l = 'Nếu không ai nhầm nó với ảnh thật. Chỗ này luật để người đăng tự xét, nên phân vân thì ghi.'; }
  else { t = 'Không phải gắn'; l = 'Chỉnh kỹ thuật mà không đổi bản chất, ngữ cảnh chính thì được miễn.'; }
  $('.so', f).innerHTML = '<b>' + t + '.</b> ' + l;
};
f.addEventListener('change', ve); ve();
}); })();
