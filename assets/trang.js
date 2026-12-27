(() => {
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const KHOA = 'ail2-dadoc';
  const doc = () => { try { return JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { return {}; } };
  const luu = d => { try { localStorage.setItem(KHOA, JSON.stringify(d)); } catch { /* trình duyệt chặn lưu: vẫn đọc bài được */ } };
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
  const so = (x, n = 1) => Number(x).toLocaleString('vi-VN', { maximumFractionDigits: n });

  // Đăng ký: bài học cho đọc hết tầng Hiểu nhanh, cuộn tới Cơ chế mới hỏi; bản tin và tự kiểm tra hỏi lúc mở (Nam OK 27/12/2026). Dùng lại khoá của trang cũ, người đã đăng ký không phải điền lại.
  const HO_SO = 'ai-literacy-profile', GUI = document.body.dataset.dangky, hoSo = () => { try { return JSON.parse(localStorage.getItem(HO_SO)) || {}; } catch { return {}; } };
  const cat = h => { try { localStorage.setItem(HO_SO, JSON.stringify(h)); localStorage.setItem('ai-literacy-onboarded', 'true'); } catch { /* không lưu được thì lần sau hỏi lại */ } };
  // Chỉ gửi từ trang thật, để lúc chạy thử không ghi dòng rác vào sheet. Mất mạng thì giữ cờ cho, lần sau gửi lại.
  async function gui(h) {
    if (location.protocol !== 'https:' || /^(localhost|127\.|\[)/.test(location.hostname)) return;
    const { cho, ...d } = h;
    try { await fetch(GUI, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) }); cat(d); } catch { cat({ ...d, cho: true }); }
  }
  const cu = hoSo(), form = $('#dangky');
  if (cu.cho) gui(cu);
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
      const f = e.target, o = [['ten', f.ten.value.trim(), 'Bạn chưa ghi tên.'], ['email', /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.email.value.trim()), 'Email chưa đúng, ví dụ đúng: ten@congty.vn.'], ['dongy', f.dongy.checked, 'Bạn cần đồng ý trước khi vào học.']];
      let dau; o.forEach(([n, dat, loi]) => { $(`#loi-${n}`).textContent = dat ? '' : loi; f[n].setAttribute('aria-invalid', !dat); if (!dat) dau ??= f[n]; });
      if (dau) return dau.focus();
      const h = { persona: '', name: f.ten.value.trim(), email: f.email.value.trim(), company: f.congty.value.trim(), timestamp: new Date().toISOString() };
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
    $$('.otang').forEach(o => $$('i', o).forEach(i => i.classList.toggle('da', !!d[o.dataset.slug]?.includes(i.dataset.t))));
    $$('.xong').forEach(b => { const x = !!d[b.dataset.slug]?.includes(b.dataset.t); b.setAttribute('aria-pressed', x); b.textContent = x ? 'Đã đọc' : 'Đánh dấu đã đọc'; });
    const t = $('.tiendo'), n = Object.values(d).filter(x => x.length).length;
    if (t) { t.hidden = !n; t.textContent = `Bạn đã đọc ${n} trên ${$$('.phan li').length} bài. Tiến độ lưu trên máy này.`; }
  }
  $$('.xong').forEach(b => b.addEventListener('click', () => {
    const d = doc(), a = new Set(d[b.dataset.slug] || []); a.has(b.dataset.t) ? a.delete(b.dataset.t) : a.add(b.dataset.t); d[b.dataset.slug] = [...a]; luu(d); veTienDo();
  }));
  veTienDo();

  // Mục lục gập lại trên điện thoại
  const ban = $('.ban > details'), hep = matchMedia('(max-width:900px)');
  if (ban) { const dat = () => { ban.open = !hep.matches; }; dat(); hep.addEventListener('change', dat); }

  // Tìm bài, gõ không dấu cũng ra
  const bo = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
  const tim = $('#tim');
  if (tim) tim.addEventListener('input', () => {
    const q = bo(tim.value.trim()); let co = 0;
    $$('.phan').forEach(p => { let n = 0; $$('li, .li', p).forEach(l => { const k = bo(l.dataset.tim).includes(q); l.hidden = !k; n += k; }); p.hidden = !n; co += n; });
    $('.khongthay').hidden = !!co;
  });

  // Thước tầng
  const thuoc = $$('.thuoc a');
  if (thuoc.length) {
    const ve = () => { let c = thuoc[0]; thuoc.forEach(a => { if ($(a.hash).getBoundingClientRect().top < innerHeight * .4) c = a; }); thuoc.forEach(a => { a.classList.toggle('dang', a === c); a === c ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'); }); };
    addEventListener('scroll', ve, { passive: true }); ve();
  }
  $$('.chep').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('code', b.parentNode).textContent); b.textContent = 'Đã chép'; } catch { b.textContent = 'Chưa chép được, hãy bôi đen'; }
    setTimeout(() => { b.textContent = 'Chép'; }, 1800);
  }));

  // Tự kiểm tra
  const cau = $$('.cau');
  cau.forEach(c => $$('button', c).forEach(b => b.addEventListener('click', () => {
    const dung = !!b.dataset.d; c.dataset.kq = dung ? 'd' : 's'; $$('button', c).forEach(x => { x.disabled = true; if (x.dataset.d) x.classList.add('dung'); }); if (!dung) b.classList.add('sai');
    $('.vi b', c).textContent = dung ? 'Đúng.' : 'Chưa đúng.'; $('.vi', c).hidden = false;
    const xong = cau.filter(x => x.dataset.kq).length; $('.ktso').innerHTML = `Đúng <b>${cau.filter(x => x.dataset.kq === 'd').length}</b> trên ${xong} câu đã làm${xong === cau.length ? '. Hết câu hỏi.' : '.'}`;
  })));

  // Video: chỉ tải trình phát của YouTube khi người đọc bấm
  $$('[data-yt]').forEach(b => b.addEventListener('click', () => { const f = document.createElement('iframe'); f.src = `https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1&cc_load_policy=1&cc_lang_pref=vi&hl=vi`; f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; b.replaceWith(f); f.focus(); }));

  // Hình vẽ từng bước: <figure class="hinh" data-buoc> có svg với các phần tử data-b="n" (hiện từ bước n) hoặc data-b="n-m" (chỉ hiện từ n tới m), và <ol class="loi"> mỗi bước một câu.
  $$('[data-buoc]').forEach(f => {
    const loi = $$('.loi > li', f), N = loi.length, dk = document.createElement('div'); let b = 1, hen;
    dk.className = 'dieukhien'; dk.innerHTML = `<button type="button" class="chay">Chạy</button><button type="button" class="lui" aria-label="Bước trước">Trước</button><button type="button" class="toi" aria-label="Bước sau">Sau</button><span aria-live="polite"></span>`; $('.loi', f).after(dk);
    const ve = () => { $$('[data-b]', f).forEach(e => { const [tu, den = N] = e.dataset.b.split('-').map(Number); e.classList.toggle('an', b < tu || b > den); }); loi.forEach((l, i) => { l.hidden = i !== b - 1; }); $('span', dk).textContent = `Bước ${b} trên ${N}`; $('.lui', dk).disabled = b === 1; $('.toi', dk).disabled = b === N; f.dataset.o = b; };
    const dung = () => { clearInterval(hen); hen = 0; $('.chay', dk).textContent = b === N ? 'Chạy lại' : 'Chạy'; };
    $('.chay', dk).addEventListener('click', () => { if (hen) return dung(); if (b === N) b = 1; ve(); $('.chay', dk).textContent = 'Dừng'; hen = setInterval(() => { b++; ve(); if (b >= N) dung(); }, +f.dataset.buoc || 3200); });
    $('.lui', dk).addEventListener('click', () => { dung(); b--; ve(); dung(); }); $('.toi', dk).addEventListener('click', () => { dung(); b++; ve(); dung(); }); ve();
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
      w.forEach((v, i) => { g += `<circle cx="${X(v)}" cy="44" r="5" fill="#15181c" fill-opacity=".7"/><circle cx="${X(q[i])}" cy="140" r="6" fill="var(--p)" fill-opacity=".75"/>`; });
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
    const link = u => /^https?:\/\//.test(u || '') ? esc(u) : '';
    const bai = (t, lop = '') => { const u = link(t.url); return `<article class="${lop}"><h3>${u ? `<a href="${u}" target="_blank" rel="noopener">${esc(t.headline)}</a>` : esc(t.headline)}</h3>${t.summary ? `<p>${esc(t.summary)}</p>` : ''}${t.why ? `<p class="vi">${esc(t.why)}</p>` : ''}${t.source ? `<small>${esc(t.source)}</small>` : ''}</article>`; };
    const muc = (ten, ds) => ds?.length ? `<h2>${esc(ten)}</h2>${ds.map(t => bai(t)).join('')}` : '';
    const lay = async f => { const r = await fetch(goc + f + '?t=' + Date.now()); if (!r.ok) throw Error(r.status); return r.json(); };
    async function mo(d) {
      hop.innerHTML = '<p>Đang tải bản tin…</p>';
      try {
        const j = await lay(d ? d.replaceAll('-', '/') + '.json' : 'latest.json'); let h = j.top_story ? bai(j.top_story, 'dautrang') : '';
        if (j.sections) h += j.sections.map(s => muc(s.label, s.items)).join('');
        for (const k in TEN) h += muc(TEN[k], j[k]);
        const r = j.trending_board?.repos?.filter(x => x.gained?.week).sort((a, b) => b.gained.week - a.gained.week).slice(0, 10);
        if (r?.length) h += muc('Dự án mã nguồn mở được chú ý trong tuần', r.map(x => ({ headline: x.repo, summary: x.headline || x.intro || x.description, url: x.url, source: `Thêm ${so(x.gained.week, 0)} sao trong tuần, tổng ${so(x.stars_total, 0)}` })));
        if (j.insight) h += `<h2>Nhận định</h2>${esc(j.insight).split(/\n\n+/).map(p => `<p>${p.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')}</p>`).join('')}`;
        hop.innerHTML = h; return j.date;
      } catch { hop.innerHTML = '<p>Chưa tải được bản tin. Kiểm tra mạng rồi tải lại trang, hoặc chọn một ngày khác.</p>'; }
    }
    (async () => {
      const moi = await mo();
      try { const ds = (await lay('archive-index.json')).dates || []; chon.innerHTML = ds.map(d => `<option value="${d}"${d === moi ? ' selected' : ''}>${ngay(d)}</option>`).join(''); } catch { chon.closest('label').hidden = true; }
      chon.addEventListener('change', () => mo(chon.value));
    })();
  }
})();
