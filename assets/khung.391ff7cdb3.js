// Chống nhúng trang vào khung (iframe) của trang khác. GitHub Pages không cho đặt header, mà frame-ancestors không chạy trong thẻ meta,
// nên chặn bằng script: giấu trang, thử đưa cửa sổ ngoài về trang thật, không được thì chỉ để lại một đường link.
// Tải trước mọi script khác (không defer). Khung cấm script (sandbox) thì file này không chạy, nhưng khi đó form và mọi nút cũng không chạy.
if (self !== top) {
  window.AIL_KHUNG = true;
  document.documentElement.style.display = 'none';
  try { top.location.replace(self.location.href); } catch { /* khung cấm đổi địa chỉ cửa sổ ngoài */ }
  document.addEventListener('DOMContentLoaded', () => {
    const a = document.createElement('a'); a.href = self.location.href; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Mở AI Literacy ở trang thật';
    const p = document.createElement('p'); p.style.cssText = 'margin:24px;font:18px/1.5 system-ui,sans-serif'; p.append(a);
    document.body.replaceChildren(p); document.documentElement.style.display = '';
  });
}
