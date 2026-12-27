(() => {
  if (window.AIL_KHUNG) return; // trang đang bị nhúng trong khung của trang khác, assets/khung.js đã chặn
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const KHOA = 'ail2-dadoc';
  const doc = () => { try { return JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { return {}; } };
  const luu = d => { try { localStorage.setItem(KHOA, JSON.stringify(d)); } catch { /* trình duyệt chặn lưu: vẫn đọc bài được */ } };
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
  const so = (x, n = 1) => Number(x).toLocaleString('vi-VN', { maximumFractionDigits: n });

  const it = matchMedia('(prefers-reduced-motion:reduce)');

  // Đăng ký: bài học cho đọc hết tầng Hiểu nhanh, cuộn tới Cơ chế mới hỏi; bản tin và tự kiểm tra hỏi lúc mở (Nam OK 27/12/2026). Dùng lại khoá của trang cũ, người đã đăng ký không phải điền lại.
  const HO_SO = 'ai-literacy-profile', GUI = document.body.dataset.dangky, hoSo = () => { try { return JSON.parse(localStorage.getItem(HO_SO)) || {}; } catch { return {}; } };
  const cat = h => { try { localStorage.setItem(HO_SO, JSON.stringify(h)); localStorage.setItem('ai-literacy-onboarded', 'true'); } catch { /* không lưu được thì lần sau hỏi lại */ } };
  // Chỉ gửi từ trang thật, để lúc chạy thử không ghi dòng rác vào sheet. Mất mạng thì giữ cờ cho, lần sau gửi lại.
  async function gui(h) {
    if (location.protocol !== 'https:' || /^(localhost|127\.|\[)/.test(location.hostname)) return;
    const { cho, ...d } = h;
    if (!/^https:\/\/script\.google\.com\/macros\/s\/[\w-]+\/exec$/.test(GUI)) return;
    // Chặn gửi dồn: mỗi máy cách nhau ít nhất 30 giây, một ngày tối đa 3 lần. Bị chặn thì giữ cờ chờ, lần mở trang sau gửi tiếp.
    const NHIP = 'ail2-gui', luc = Date.now(); let nk = []; try { nk = (JSON.parse(localStorage.getItem(NHIP)) || []).filter(x => typeof x === 'number' && x <= luc && luc - x < 864e5); } catch { /* sổ hỏng thì coi như chưa gửi lần nào */ }
    if (nk.length >= 3 || luc - (nk.at(-1) || 0) < 3e4) return cat({ ...d, cho: true });
    try { localStorage.setItem(NHIP, JSON.stringify([...nk, luc])); } catch { /* không ghi được sổ thì vẫn gửi */ }
    try { await fetch(GUI, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/json' }, referrerPolicy: 'no-referrer', body: JSON.stringify(d) }); cat(d); } catch { cat({ ...d, cho: true }); }
  }
  const cu = hoSo(), form = $('#dangky');
  const gon = (x, n) => String(x ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);
  if (cu.cho) gui({ persona: '', name: gon(cu.name, 80), email: gon(cu.email, 120), company: gon(cu.company, 120), timestamp: gon(cu.timestamp, 30), cho: true });
  if (form && !cu.email) {
    let xong = false; const moc = $('#coche'), mo = () => { if (!xong && !form.open) form.showModal(); };
    if (moc) {
      // Chỉ hỏi khi người đọc tự cuộn tới, để người vừa từ trang tìm kiếm vào không bị che bài.
      addEventListener('scroll', () => { if (moc.getBoundingClientRect().top < innerHeight * .4) mo(); }, { passive: true });
      form.addEventListener('close', () => { if (!xong) $('#nhanh .het').scrollIntoView({ block: 'center', behavior: 'instant' }); });
      $('.lui', form).addEventListener('click', () => form.close());
    } else {
      mo(); form.addEventListener('close', mo); // Chrome cho Esc lần hai đóng hộp dù đã chặn cancel
    }
    $('form', form).addEventListener('submit', e => {
      e.preventDefault();
      const f = e.target, o = [['ten', f.ten.value.trim(), 'Bạn chưa ghi tên.'], ['email', /^[A-Za-z0-9._%+'-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}$/.test(f.email.value.trim()), 'Email chưa đúng, ví dụ đúng: ten@congty.vn.'], ['dongy', f.dongy.checked, 'Bạn cần đồng ý trước khi vào học.']];
      let dau; o.forEach(([n, dat, loi]) => { $(`#loi-${n}`).textContent = dat ? '' : loi; f[n].setAttribute('aria-invalid', !dat); if (!dat) dau ??= f[n]; });
      if (dau) return dau.focus();
      const h = { persona: '', name: gon(f.ten.value, 80), email: gon(f.email.value, 120), company: gon(f.congty.value, 120), timestamp: new Date().toISOString() };
      cat(h); gui(h); xong = true; form.close();
    });
  }

  // Tiến độ ở trang cũ: bài cũ đã học thì coi như đọc xong tầng Hiểu nhanh của bài mới gộp nó vào. Chuyển một lần.
  try {
    const cuHoc = JSON.parse(localStorage.getItem('ai-literacy-learned') || '{}'), BAI_CU = {"agent-reality":"tu-kiem-thu","gateway":"van-hanh","docker":"van-hanh","ai-cost-optimization":"chi-phi","ollama":"may-minh-hay-cloud","local-vs-cloud":"may-minh-hay-cloud","gpu":"gpu-bo-nho","model-i2v-audio-snapshot":"benchmark","model-t2v-audio-snapshot":"benchmark","model-edit-snapshot":"benchmark","model-t2i-snapshot":"benchmark","benchmarks":"benchmark","ai-risk-mgmt":"du-lieu-rieng-tu","version-control":"agent-viet-code","vibe-coding":"agent-viet-code","coding-agents":"agent-viet-code","enterprise-agents":"quy-trinh","agent-frameworks":"quy-trinh","orchestration":"quy-trinh","workflow-automation":"quy-trinh","agentic-workflow":"quy-trinh","ai-image-automation-levels":"agent","computer-use":"agent","coding-agent-vs-chat":"agent","ai-agents-overview":"agent","agent-concept":"agent","mcp":"cong-cu-mcp","rag":"rag","breaking-changes":"api","api":"api","video-models":"video","interpolation":"video","video-gen-deep":"video","consistency":"giu-nhan-vat","cfg":"dieu-khien-anh","i2i":"dieu-khien-anh","latent-space":"embedding","diffusion":"ve-tu-nhieu","ai-safety":"day-nghe-loi","training":"hoc-tu-sai-so","lora-deep":"tinh-chinh","vision-resolution":"nhin-hinh","multimodal-deep":"nhin-hinh","multimodal":"nhin-hinh","thinking-modes":"suy-luan","llm":"chon-chu-tiep-theo","attention-deep":"attention","transformer":"attention","tokenizer":"token","tokens":"token","subscription-vs-api":"goi-thang-va-api","hermes":"model-mo","opensource":"model-mo","model-general-snapshot":"chon-model","trilemma-llm":"chon-model","model-choosing":"chon-model","ai-legal-compliance":"luat-ban-quyen","ai-limitations":"lam-duoc-gi","context-deep":"ngu-canh","context-window":"ngu-canh","prompt-cookbook-conceptual":"giao-viec","prompt-eng":"giao-viec","ai-jobs":"lam-duoc-gi","ai-vision":"agi","ani-agi-asi":"agi","ai-history":"lich-su-ai","ai-now":"ai-la-gi"};
    if (!localStorage.getItem(KHOA) && Object.keys(cuHoc).length) { const d = {}; for (const c in cuHoc) if (cuHoc[c] && BAI_CU[c]) d[BAI_CU[c]] = ['nhanh']; luu(d); }
  } catch { /* dữ liệu cũ hỏng thì bắt đầu lại */ }

  // Tiến độ
  function veTienDo() {
    const d = doc();
    $$('.otang').forEach(o => { o.classList.toggle('co', !!d[o.dataset.slug]?.length); $$('i', o).forEach(i => i.classList.toggle('da', !!d[o.dataset.slug]?.includes(i.dataset.t))); });
    $$('[data-doc]').forEach(l => l.classList.toggle('da', !!d[l.dataset.doc]?.includes('nhanh')));
    // Con đường 16 bài: đọc xong tầng Hiểu nhanh của bài nào thì đoạn đường ấy sáng
    const li = $$('.d-khung li'), da = li.map(l => !!d[l.dataset.slug]?.includes('nhanh')), sang = da.filter(Boolean).length, k = da.indexOf(false);
    li.forEach((l, i) => { l.classList.toggle('da', da[i]); l.classList.toggle('toi', i === k); $('button', l).setAttribute('aria-pressed', da[i]); });
    $$('.d-duong .s').forEach((s, i) => s.classList.toggle('co', da[i]));
    if (li.length) { $('.d-dem').textContent = sang ? `Đã sáng ${sang} trên ${li.length} bài.` : ''; const a = $('.duong .nut'); a.href = $('a', li[k < 0 ? 0 : k]).getAttribute('href'); a.textContent = k < 0 ? 'Đọc lại từ bài 1' : sang ? `Đi tiếp bài ${k + 1}` : 'Bắt đầu từ bài 1'; }
    $$('.xong').forEach(b => { const x = !!d[b.dataset.slug]?.includes(b.dataset.t); b.setAttribute('aria-pressed', x); b.textContent = x ? 'Đã đọc' : 'Đánh dấu đã đọc'; });
    const t = $('.tiendo'), n = Object.values(d).filter(x => x.length).length;
    if (t) { t.hidden = !n; t.textContent = `Bạn đã đọc ${n} trên ${$$('.m-bai li').length} bài. Tiến độ lưu trên máy này.`; }
  }
  const doi = (slug, t) => { const d = doc(), a = new Set(d[slug] || []); a.has(t) ? a.delete(t) : a.add(t); d[slug] = [...a]; luu(d); veTienDo(); };
  $$('.xong').forEach(b => b.addEventListener('click', () => doi(b.dataset.slug, b.dataset.t)));
  veTienDo();

  // Con đường 16 bài: nối tâm các trạm, hết hàng thì quành sang hàng dưới
  const kd = $('.d-khung');
  const veDuong = () => {
    const K = kd.getBoundingClientRect(); if (!K.width) return;
    const P = $$('li button', kd).map(b => { const r = b.getBoundingClientRect(); return [r.left - K.left + r.width / 2, r.top - K.top + r.height / 2]; }), mot = K.width < 530;
    const D = P.slice(1).map(([x, y], i) => {
      const [a, b] = P[i]; if (Math.abs(y - b) < 4) return `M${a} ${b}H${x}`;
      if (mot) return `M${a} ${b}C${a} ${(b + y) / 2} ${x} ${(b + y) / 2} ${x} ${y}`;
      const phai = a > K.width / 3, m = phai ? K.width - 6 : Math.min(a, x) - 74, r = Math.min(46, (y - b) / 2), s = phai ? 1 : -1;
      return `M${a} ${b}H${m - s * r}Q${m} ${b} ${m} ${b + r}V${y - r}Q${m} ${y} ${m - s * r} ${y}H${x}`;
    });
    $('.d-duong').innerHTML = D.map(d => `<path d="${d}"/>`).join('') + D.map(d => `<path class="s" pathLength="1" d="${d}"/>`).join(''); veTienDo();
  };
  if (kd) { $$('li button', kd).forEach(b => b.addEventListener('click', () => doi(b.parentNode.dataset.slug, 'nhanh'))); new ResizeObserver(veDuong).observe(kd); }

  // Mục lục toàn màn hình, gõ không dấu cũng ra. Phím / để mở. Nút Tìm bài đi theo khi đầu trang đã cuộn khuất.
  const bo = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
  const muc = $('.muc'), timBai = $('#timbai'), moMuc = $('.mo-muc');
  if (muc && moMuc) {
    const mo = () => { muc.showModal(); timBai.focus(); timBai.select(); };
    moMuc.setAttribute('role', 'button'); moMuc.setAttribute('aria-haspopup', 'dialog');
    moMuc.addEventListener('click', e => { e.preventDefault(); mo(); }); moMuc.addEventListener('keydown', e => { if (e.key === ' ') { e.preventDefault(); mo(); } });
    new IntersectionObserver(([x]) => moMuc.classList.toggle('noi', !x.isIntersecting)).observe($('.dau'));
    $('.dong', muc).addEventListener('click', () => muc.close());
    timBai.addEventListener('input', () => {
      const q = bo(timBai.value.trim()); let co = 0;
      $$('.muc-luoi section').forEach(s => { let n = 0; const phan = bo($('h2', s).textContent); $$('li', s).forEach(l => { const k = `${bo(l.textContent)} ${bo(l.dataset.tim)} ${phan}`.includes(q); l.hidden = !k; n += k; }); s.hidden = !n; co += n; });
      $('.khongthay', muc).textContent = !q ? '' : co ? `${co} bài khớp.` : 'Không có bài nào khớp. Thử một chữ ngắn hơn, ví dụ “token”.';
    });
    timBai.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); muc.close(); } if (e.key === 'Enter' && timBai.value.trim()) $('.muc-luoi section:not([hidden]) li:not([hidden]) a')?.click(); });
    muc.addEventListener('click', e => { if (e.target.closest('a')) muc.close(); });
    addEventListener('keydown', e => { if (e.key === '/' && !$('dialog[open]') && !e.ctrlKey && !e.metaKey && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) { e.preventDefault(); mo(); } });
  }
  // Tìm trong từ điển
  const tim = $('#tim');
  if (tim) tim.addEventListener('input', () => {
    const q = bo(tim.value.trim()); let co = 0;
    $$('.phan').forEach(p => { let n = 0; $$('.li', p).forEach(l => { const k = bo(l.dataset.tim).includes(q); l.hidden = !k; n += k; }); p.hidden = !n; co += n; });
    $('.tim .khongthay').hidden = !!co;
  });

  // <VACH> build.mjs dùng lại đúng đoạn này để dựng sẵn dải vạch đầu tiên vào HTML, nên trang không giật lúc tải và tắt JS vẫn thấy
  const MAU = [['#c9321c', '#fff'], ['#f2a14a', '#14150f'], ['#1b3fae', '#fff'], ['#f4d03a', '#14150f'], ['#1d5139', '#fff'], ['#f0b9c0', '#14150f'], ['#54192c', '#fff'], ['#a5d6d0', '#14150f'], ['#14150f', '#fff']];
  const ten = t => ({ ',': 'phẩy', '.': 'chấm' })[t.trim()] || t.trim();
  const veVach = (b, n) => {
    let con = 100; return b.map(([t, p], i) => {
      con -= p; const [v, c] = MAU[(i + n * 2) % 9];
      return `<button type="button" style="--p:${p};--v:${v};--c:${c};--co:${Math.round(Math.min(230, 12 + p * 3.7))}px;--co-dt:${Math.round(Math.min(120, 22 + p * 1.7))}px" class="${p < 4 ? 'hep' : ''}" data-i="${i}" aria-label="${esc(ten(t))}, ${so(p)} phần trăm"><b>${esc(ten(t))}</b><span>${so(p)}%</span></button>`;
    }).join('') + (con >= 1 ? `<div class="con" style="--p:${con.toFixed(1)}"><span>${so(con, 0)}% còn lại chia cho những chữ khác</span></div>` : '');
  };
  // </VACH>

  // Đầu trang chủ: câu viết dở. Mỗi vạch là một chữ, rộng theo phần trăm.
  const choi = $('.choi');
  if (choi) {
    const { goc, cay } = JSON.parse($('script', choi).textContent), cau = $('.cau', choi), vach = $('.vach', choi), noi = $('.noi', choi), lai = $('.lai', choi), LOI = noi.textContent;
    let da = [], nhanh = cay, co = 0, daVe = false;
    // Cỡ chữ lớn nhất mà cả câu còn nằm trong khung; câu dài ra thì khung hình như lùi lại
    const vua = dong => {
      const k = cau.parentElement, W = k.clientWidth - 2 * parseFloat(getComputedStyle(k).paddingLeft), H = k.clientHeight; if (W <= 0) return;
      let a = 20, b = 420; while (b - a > 1) { const g = (a + b) / 2; cau.style.fontSize = g + 'px'; cau.scrollHeight <= H && cau.scrollWidth <= W + 1 ? a = g : b = g; }
      cau.style.fontSize = a + 'px'; if (dong && co && !it.matches && cau.animate) cau.animate([{ transform: `scale(${co / a})` }, { transform: 'none' }], { duration: 480, easing: 'cubic-bezier(.2,.8,.2,1)' }); co = a;
    };
    const veCau = () => { cau.innerHTML = esc(goc) + da.map(x => `<i style="--v:${x.v};--c:${x.c}">${esc(x.t)}</i>`).join(''); };
    const loi = b => (b[0][1] > 60 ? `Lần này model khá chắc: “${ten(b[0][0])}” chiếm ${so(b[0][1])}%.` : `Chữ vừa bấm đã thành một phần của câu, nên bảng được tính lại. Đứng đầu là “${ten(b[0][0])}”, ${so(b[0][1])}%.`);
    // Vạch hẹp thì chữ dựng dọc, vạch vừa thì chữ thu lại cho lọt
    const vuaVach = () => {
      if (innerWidth <= 760) return; $$('button', vach).forEach(e => { $('b', e).style.fontSize = ''; e.classList.toggle('hep', e.clientWidth < 62); });
      $$('button:not(.hep) b', vach).forEach(e => { const r = e.parentNode.clientWidth - 22, w = document.createRange(); w.selectNodeContents(e); const d = w.getBoundingClientRect().width; if (d > r) e.style.fontSize = Math.max(16, parseFloat(getComputedStyle(e).fontSize) * r / d) + 'px'; });
    };
    const veDai = () => {
      lai.hidden = !da.length;
      if (typeof nhanh === 'string') {
        vach.innerHTML = `<div class="cuoi">${nhanh ? 'Từ đây máy tự viết nốt, lần nào cũng lấy mẩu cao nhất.' : 'Dấu chấm. Câu dừng ở đây.'}</div>`; noi.textContent = 'Viết lại từ đầu rồi rẽ khác một chữ, bạn sẽ được câu khác.'; return;
      }
      if (daVe) vach.innerHTML = veVach(nhanh, da.length); daVe = true;
      vuaVach();
      noi.textContent = da.length ? loi(nhanh) : LOI;
      if (!it.matches && vach.animate) [...vach.children].forEach((e, k) => e.animate([{ transform: innerWidth > 760 ? 'scaleY(0)' : 'scaleX(0)' }, { transform: 'none' }], { duration: 420, delay: k * 26, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'backwards' }));
    };
    vach.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return; const ban = e.detail === 0, x = nhanh[+b.dataset.i]; nhanh = x[2];
      da.push({ t: x[0], v: b.style.getPropertyValue('--v'), c: b.style.getPropertyValue('--c') }); if (typeof nhanh === 'string' && nhanh) da.push({ t: nhanh, v: '#fff', c: '#14150f' });
      veCau(); veDai(); vua(true); if (ban) ($('button', vach) || lai).focus();
    });
    lai.addEventListener('click', () => { da = []; nhanh = cay; veCau(); veDai(); vua(true); $('button', vach).focus({ preventScroll: true }); });
    veDai(); vua(); document.fonts?.ready.then(() => { vua(); vuaVach(); }); let w = 0; new ResizeObserver(() => { if (choi.clientWidth !== w) { w = choi.clientWidth; vua(); vuaVach(); } }).observe(choi);
  }

  // Bánh xe mở bài Chọn chữ tiếp theo: bốc theo đúng phần trăm, kim ở bên trái
  const banh = $('.mb-banh');
  if (banh) {
    const o = JSON.parse($('script', banh).textContent), g = $('.quay', banh), cau = $('.mb-cau'), nut = $('.quay-nut'); let goc = 171.6, hen;
    nut.addEventListener('click', () => {
      let u = Math.random() * o.reduce((a, x) => a + x[1], 0), i = 0, c = 0; while (i < o.length - 1 && (u -= o[i][1]) > 0) c += o[i++][1];
      const giua = (c + o[i][1] * (.25 + Math.random() * .5)) * 3.6, dich = ((180 - giua) % 360 + 360) % 360; goc += (it.matches ? 0 : 1080) + ((dich - goc) % 360 + 360) % 360;
      g.style.setProperty('--g', goc + 'deg'); clearTimeout(hen); nut.disabled = !it.matches; cau.innerHTML = '<span>Sáng nay tôi ăn</span>';
      hen = setTimeout(() => { nut.disabled = false; nut.textContent = 'Quay lại lần nữa'; const cuoi = i === o.length - 1; cau.innerHTML = `<span>Sáng nay tôi ăn</span><i>${esc(cuoi ? '…' : o[i][0].trim() || 'dấu cách')}</i><small>${cuoi ? 'một mẩu hiếm, ngoài 40 mẩu đầu bảng' : so(o[i][1]) + '%'}</small>`; }, it.matches ? 0 : 3300);
    });
  }

  // Đang đọc tới đâu: tầng và mục
  const theo = (ds, lay, nhom) => { const io = new IntersectionObserver(x => x.forEach(e => { const a = e.isIntersecting && lay(e.target); if (!a) return; $$(nhom).forEach(k => { k.classList.remove('dang'); k.removeAttribute('aria-current'); }); a.classList.add('dang'); a.setAttribute('aria-current', 'true'); }), { rootMargin: '-15% 0px -70% 0px' }); ds.forEach(e => io.observe(e)); };
  theo($$('.tang[id]'), e => $(`.thuoc a[href="#${e.id}"]`), '.thuoc a'); theo($$('.cotchu > h3[id]'), e => $(`.t-muc a[href="#${e.id}"]`), '.t-muc a');
  $$('.chep').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('code', b.parentNode).textContent); b.textContent = 'Đã chép'; } catch { b.textContent = 'Chưa chép được, hãy bôi đen'; }
    setTimeout(() => { b.textContent = 'Chép'; }, 1800);
  }));

  // Tự kiểm tra
  const cau = $$('fieldset.cau');
  cau.forEach(c => $$('button', c).forEach(b => b.addEventListener('click', () => {
    const dung = !!b.dataset.d; c.dataset.kq = dung ? 'd' : 's'; $$('button', c).forEach(x => { x.disabled = true; if (x.dataset.d) x.classList.add('dung'); }); if (!dung) b.classList.add('sai');
    $('.vi b', c).textContent = dung ? 'Đúng.' : 'Chưa đúng.'; $('.vi', c).hidden = false;
    const xong = cau.filter(x => x.dataset.kq).length; $('.ktso').innerHTML = `Đúng <b>${cau.filter(x => x.dataset.kq === 'd').length}</b> trên ${xong} câu đã làm${xong === cau.length ? '. Hết câu hỏi.' : '.'}`;
  })));

  // Video: chỉ tải trình phát của YouTube khi người đọc bấm
  $$('[data-yt]').forEach(b => b.addEventListener('click', () => { const f = document.createElement('iframe'); f.src = `https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1&cc_load_policy=1&cc_lang_pref=vi&hl=vi`; f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; b.replaceWith(f); f.focus(); }));

  // Hình nhiều bước. data-b="n" hiện từ bước n, "n-m" chỉ hiện từ n tới m.
  // data-dien: hình cận cảnh, tự chạy một lượt. data-buoc: hình trong bài, <ol class="loi"> mỗi bước một câu, có nút, tự chạy khi cuộn tới.
  const datBuoc = (f, b) => $$('[data-b]', f).forEach(e => { const [tu, den = 99] = e.dataset.b.split('-').map(Number); e.removeAttribute('data-an'); e.classList.toggle('an', b < tu || b > den); });
  const thay = new IntersectionObserver(ds => ds.forEach(x => { const f = x.target; x.isIntersecting ? f._vao?.() : f._ra?.(); }), { threshold: .45 });
  $$('[data-dien]').forEach(f => {
    const N = +f.dataset.toi || Math.max(1, ...$$('[data-b]', f).map(e => +e.dataset.b.split('-')[0])); if (N < 2 || it.matches) return;
    let b = 0, hen; const chay = () => { b++; datBuoc(f, b); if (b >= N) { clearInterval(hen); f._vao = null; } };
    f._vao = () => { clearInterval(hen); if (!b) chay(); hen = setInterval(chay, +f.dataset.dien); }; f._ra = () => clearInterval(hen); thay.observe(f);
  });
  $$('[data-buoc]').forEach(f => {
    const loi = $$('.loi > li', f), N = loi.length, dk = document.createElement('div'); let b = 1, hen;
    dk.className = 'dieukhien'; dk.innerHTML = '<button type="button" class="chay">Chạy</button><button type="button" class="lui" aria-label="Bước trước">Trước</button><button type="button" class="toi" aria-label="Bước sau">Sau</button><span></span>'; $('.loi', f).after(dk);
    const ve = () => { datBuoc(f, b); loi.forEach((l, i) => { l.hidden = i !== b - 1; }); $('span', dk).textContent = `Bước ${b} trên ${N}`; $('.lui', dk).disabled = b === 1; $('.toi', dk).disabled = b === N; f.dataset.o = b; };
    const dung = () => { clearInterval(hen); hen = 0; $('.chay', dk).textContent = b === N ? 'Chạy lại' : 'Chạy'; };
    const chay = () => { if (b === N) b = 1; ve(); $('.chay', dk).textContent = 'Dừng'; hen = setInterval(() => { b++; ve(); if (b >= N) { dung(); f._vao = null; } }, +f.dataset.buoc || 3200); };
    const tay = g => () => { f._vao = null; $('span', dk).setAttribute('aria-live', 'polite'); g(); }; // người đọc đã tự bấm thì thôi tự chạy
    $('.chay', dk).addEventListener('click', tay(() => (hen ? dung() : chay()))); $('.lui', dk).addEventListener('click', tay(() => { dung(); b--; ve(); dung(); })); $('.toi', dk).addEventListener('click', tay(() => { dung(); b++; ve(); dung(); })); ve();
    if (!it.matches) { f._vao = () => { if (!hen) chay(); }; f._ra = () => { if (hen) dung(); }; thay.observe(f); }
  });

  // Hình tương tác
  const duLieu = $('[data-hinh=hoi20] script') && JSON.parse($('[data-hinh=hoi20] script').textContent);
  const lay = f => { const [c, m, l = 'ep'] = $$('input:checked', f).map(i => i.value); return duLieu.find(k => k.c === c && k.m === m && k.l === l); };
  const cot = (hang, max = 100) => hang.map(([t, p]) => `<div><b>${esc(t)}</b><i style="width:${p / max * 100}%"></i><span>${so(p)}%</span></div>`).join('');
  window.AIL = { $, $$, esc, so, cot }; // cho hình riêng của từng bài, assets/hinh/*.js
  const HINH = {
    hoi20(f) {
      const k = lay(f), dem = z => k.loai.filter(x => x === z).length, d = dem('d'), kb = dem('k'), sai = dem('s'), khac = new Set(k.lan.filter((x, i) => k.loai[i] === 's')).size;
      $('.so', f).innerHTML = `Đúng <b>${d}</b>, sai <b>${sai}</b>, nói không biết <b>${kb}</b>. ${khac > 1 ? `Các câu sai có ${khac} đáp án khác nhau. ` : ''}Đáp án đúng: ${esc(k.dung)}.`;
      $('.o20', f).innerHTML = k.lan.map((x, i) => `<li${{ d: ' class="dung"', k: ' class="kb"' }[k.loai[i]] || ''}>${esc(x)}</li>`).join('');
    },
    token(f) { const k = lay(f); $('.cot', f).innerHTML = cot(k.dau.filter(x => x[1] >= .5)); $('.so', f).innerHTML = `Trên màn hình bạn chỉ thấy: <strong>${esc(k.t0)}</strong>`; },
    nhom(f) {
      const b = JSON.parse($('script', f).textContent).find(x => String(x.bit) === $('input:checked', f).value), c = $('.cot', f);
      c.style.setProperty('--cot', '112px'); c.innerHTML = cot([['Cả ma trận', b.ca_ma_tran], ['Nhóm 128', b.nhom_128], ['Nhóm 32', b.nhom_32]]);
    },
    keobit(f) {
      const w = JSON.parse($('script', f).textContent), b = +$('input', f).value, M = 2 ** (b - 1) - 1, m = Math.max(...w.map(Math.abs)), s = m / M;
      const X = v => 320 + v / m * 300, q = w.map(v => Math.round(v / s) * s); let g = '';
      for (let i = -M; i <= M; i++) g += `<path d="M${X(i * s)} 128V152" stroke="#8b949e" stroke-width="${b > 6 ? .6 : 1.4}"/>`;
      w.forEach((v, i) => { g += `<path d="M${X(v)} 44L${X(q[i])} 140" stroke="var(--p)" stroke-opacity=".3"/>`; });
      w.forEach((v, i) => { g += `<circle cx="${X(v)}" cy="44" r="5" fill="currentColor" fill-opacity=".7"/><circle cx="${X(q[i])}" cy="140" r="6" fill="var(--p)" fill-opacity=".75"/>`; });
      $('svg', f).innerHTML = g;
      const e = Math.sqrt(w.reduce((a, v, i) => a + (v - q[i]) ** 2, 0) / w.reduce((a, v) => a + v * v, 0)) * 100;
      $('output', f).textContent = b; $('.so', f).innerHTML = `Thước có <b>${2 * M + 1}</b> vạch, trọng số lệch trung bình <b>${so(e)}%</b>`;
    },
  };
  $$('[data-hinh]').forEach(f => { const ve = () => HINH[f.dataset.hinh](f); f.addEventListener('input', ve); ve(); });

  // Bản tin: đọc nguyên JSON do engine ghi vào news/ và eco/
  const tin = $('[data-tin]');
  if (tin) {
    const goc = document.body.dataset.goc + tin.dataset.tin + '/', hop = $('#tin'), chon = $('#ngay');
    const TEN = { quick_hits: 'Tin nhanh', model_updates: 'Model mới và đổi giá', production: 'AI trong sản xuất hình ảnh', research: 'Nghiên cứu', business: 'Kinh doanh', society: 'Xã hội và chính sách', opensource: 'Mã nguồn mở', vietnam: 'Việt Nam' };
    const ngay = s => s.split('-').reverse().join('/');
    // JSON tin do máy ghi, chữ gốc lấy từ bài báo lạ rồi đi qua model: coi như chữ của người lạ.
    // Mọi chữ chỉ vào trang bằng textContent (trình duyệt không đọc nó như HTML), link chỉ nhận https, mọi thứ có trần độ dài.
    const chu = (x, dai = 2000) => (typeof x === 'string' || typeof x === 'number' ? String(x) : '').replace(/[\u0000-\u0008\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]/g, '').trim().slice(0, dai);
    const link = u => { try { const x = new URL(chu(u)); return x.protocol === 'https:' && !x.username && !x.password ? x.href : ''; } catch { return ''; } };
    const mang = (x, n) => (Array.isArray(x) ? x.slice(0, n).filter(y => y && typeof y === 'object') : []);
    const the = (ten, lop, ...con) => { const e = document.createElement(ten); if (lop) e.className = lop; e.append(...con.filter(Boolean)); return e; };
    const bai = (t, lop = '') => {
      const u = link(t.url), ten = chu(t.headline, 300), tom = chu(t.summary), vi = chu(t.why), ng = chu(t.source, 160); let d = ten;
      if (u && ten) { d = the('a', '', ten); d.href = u; d.target = '_blank'; d.rel = 'noopener'; }
      return the('article', lop, the(lop ? 'h2' : 'h3', lop && 'tentin', d), tom && the('p', '', tom), vi && the('p', 'vi', vi), ng && the('small', '', ng));
    };
    const muc = (ten, ds) => { ds = mang(ds, 60); return ds.length ? [the('h2', '', chu(ten, 120)), ...ds.map(t => bai(t))] : []; };
    const ngayThat = d => { if (typeof d !== 'string' || !/^\d{4}-\d\d-\d\d$/.test(d)) return false; const x = new Date(d + 'T00:00:00Z'); return !isNaN(x) && x.toISOString().startsWith(d) && d >= '2024' && x < Date.now() + 2 * 864e5; };
    const lay = async f => { const r = await fetch(goc + f + '?t=' + Date.now()); if (!r.ok) throw Error(r.status); return r.json(); };
    async function mo(d) {
      hop.replaceChildren(the('p', '', 'Đang tải bản tin…'));
      try {
        if (d && !ngayThat(d)) throw Error('ngày lạ');
        const j = await lay(d ? d.replaceAll('-', '/') + '.json' : 'latest.json'), h = []; if (!j || typeof j !== 'object') throw Error('JSON lạ');
        if (j.top_story && typeof j.top_story === 'object') h.push(bai(j.top_story, 'dautrang'));
        for (const s of mang(j.sections, 30)) h.push(...muc(s.label, s.items));
        for (const k in TEN) h.push(...muc(TEN[k], j[k]));
        const r = mang(j.trending_board?.repos, 200).filter(x => x.gained?.week > 0).sort((a, b) => b.gained.week - a.gained.week).slice(0, 10);
        if (r.length) h.push(...muc('Dự án mã nguồn mở được chú ý trong tuần', r.map(x => ({ headline: x.repo, summary: x.headline || x.intro || x.description, url: x.url, source: `Thêm ${so(x.gained.week, 0)} sao trong tuần, tổng ${so(x.stars_total, 0)}` }))));
        const nd = chu(j.insight, 12000);
        if (nd) h.push(the('h2', '', 'Nhận định'), ...nd.split(/\n\n+/).map(p => the('p', '', ...p.split(/\*\*(.+?)\*\*/).map((x, i) => (i % 2 ? the('strong', '', x) : x)))));
        hop.replaceChildren(...h); return ngayThat(j.date) ? j.date : undefined;
      } catch { hop.replaceChildren(the('p', '', 'Chưa tải được bản tin. Kiểm tra mạng rồi tải lại trang, hoặc chọn một ngày khác.')); }
    }
    (async () => {
      const moi = await mo();
      if (!$('#lich')) return; // HTML cũ còn trong bộ nhớ đệm gặp script mới
      let ds; try { ds = (await lay('archive-index.json')).dates.filter(ngayThat).slice(-5000).sort(); } catch { ds = []; }
      if (!ds.length) return void (chon.parentElement.hidden = true);
      // Lịch tháng: chỉ ngày có bản tin mới bấm được, vì Kinh tế AI mỗi tuần chỉ ra hai số.
      const lich = $('#lich'), co = new Set(ds), thang = [...new Set(ds.map(d => d.slice(0, 7)))];
      let dang = co.has(moi) ? moi : ds.at(-1), t = thang.indexOf(dang.slice(0, 7));
      const ten = m => `Tháng ${+m.slice(5)}, ${m.slice(0, 4)}`;
      const dong = () => { lich.hidden = true; chon.setAttribute('aria-expanded', 'false'); };
      const veLich = () => {
        const m = thang[t], [n, th] = m.split('-').map(Number), lui = (new Date(n, th - 1, 1).getDay() + 6) % 7, so = new Date(n, th, 0).getDate();
        const o = Array.from({ length: so }, (_, i) => { const d = `${m}-${String(i + 1).padStart(2, '0')}`; return co.has(d) ? `<button type="button" data-ngay="${d}" aria-label="Ngày ${ngay(d)}"${d === dang ? ' aria-current="date"' : ''}>${i + 1}</button>` : `<span>${i + 1}</span>`; });
        lich.innerHTML = `<div class="dauthang"><button type="button" data-doi="-1" aria-label="Tháng trước"${t ? '' : ' disabled'}>‹</button><select aria-label="Chọn tháng và năm">${thang.map((x, i) => `<option value="${i}"${i === t ? ' selected' : ''}>${ten(x)}</option>`).join('')}</select><button type="button" data-doi="1" aria-label="Tháng sau"${t < thang.length - 1 ? '' : ' disabled'}>›</button></div><div class="cacngay">${['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'].map(x => `<b aria-hidden="true">${x}</b>`).join('')}${'<i></i>'.repeat(lui)}${o.join('')}</div>`;
      };
      chon.textContent = ngay(dang);
      chon.addEventListener('click', () => { if (!lich.hidden) return dong(); t = thang.indexOf(dang.slice(0, 7)); veLich(); lich.hidden = false; chon.setAttribute('aria-expanded', 'true'); });
      lich.addEventListener('change', e => { t = +e.target.value; veLich(); $('select', lich).focus(); });
      lich.addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return;
        if (b.dataset.doi) { t += +b.dataset.doi; veLich(); const n = $(`[data-doi="${b.dataset.doi}"]`, lich); (n.disabled ? $('select', lich) : n).focus(); return; }
        dang = b.dataset.ngay; chon.textContent = ngay(dang); dong(); chon.focus(); mo(dang);
      });
      document.addEventListener('pointerdown', e => { if (!chon.parentElement.contains(e.target)) dong(); });
      chon.parentElement.addEventListener('focusout', e => { if (e.relatedTarget && !chon.parentElement.contains(e.relatedTarget)) dong(); });
      chon.parentElement.addEventListener('keydown', e => { if (e.key === 'Escape' && !lich.hidden) { dong(); chon.focus(); } });
    })();
  }
})();
