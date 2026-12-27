(() => {
  if (window.AIL_KHUNG) return; // trang đang bị nhúng trong khung của trang khác, assets/khung.js đã chặn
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
