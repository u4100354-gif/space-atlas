'use strict';
(() => {
  const root = document.currentScript.dataset.root;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const number = new Intl.NumberFormat('ru-RU', {maximumFractionDigits:2});

  function highlightNav() {
    const path = location.pathname;
    const links = [...document.querySelectorAll('.header nav a')];
    for (const a of links) {
      const href = a.getAttribute('href') || '';
      if (href.includes('events/') && path.includes('/events/')) a.classList.add('is-active');
      else if (href.includes('deep/') && path.includes('/deep/')) a.classList.add('is-active');
      else if (href.includes('orbits/') && path.includes('/orbits/')) a.classList.add('is-active');
      else if (href.includes('library/') && path.includes('/library/')) a.classList.add('is-active');
      else if (href.includes('lab/') && path.includes('/lab/')) a.classList.add('is-active');
      else if (href.includes('#planets') && path.includes('/planets/')) a.classList.add('is-active');
    }
  }

  function initStarfield() {
    const host = document.querySelector('.hero, .chapter-hero');
    if (!host) return;
    const canvas = document.createElement('canvas');
    canvas.className = 'starfield-canvas';
    canvas.setAttribute('aria-hidden', 'true');
    host.prepend(canvas);
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const palette = ['#f4efe6', '#d8e4ff', '#ffd9b8', '#b8ccff', '#ffffff'];
    let stars = [], w = 0, h = 0, mx = 0, my = 0, tx = 0, ty = 0;

    function resize() {
      const rect = host.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = Math.max(1, Math.floor(rect.width));
      h = Math.max(1, Math.floor(rect.height));
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.min(160, Math.max(55, Math.floor((w * h) / 7800)));
      stars = Array.from({length: count}, (_, i) => {
        const seed = (i * 9301 + 49297) % 233280;
        const r1 = seed / 233280;
        const r2 = ((seed * 7 + 131) % 233280) / 233280;
        const r3 = ((seed * 13 + 733) % 233280) / 233280;
        return {
          x: r1 * w,
          y: r2 * h,
          r: 0.45 + r3 * 1.35,
          base: 0.18 + r3 * 0.58,
          phase: r1 * Math.PI * 2,
          speed: 0.4 + r2 * 1.1,
          depth: 0.25 + r3 * 0.9,
          color: palette[i % palette.length]
        };
      });
      draw(0);
    }

    function draw(time) {
      ctx.clearRect(0, 0, w, h);
      mx += (tx - mx) * 0.06;
      my += (ty - my) * 0.06;
      const t = time * 0.001;
      for (const s of stars) {
        const alpha = reduced.matches
          ? s.base
          : Math.max(0.08, Math.min(0.95, s.base + Math.sin(t * s.speed + s.phase) * 0.24));
        const px = s.x + mx * s.depth;
        const py = s.y + my * s.depth;
        ctx.globalAlpha = alpha;
        ctx.fillStyle = s.color;
        ctx.beginPath();
        ctx.arc(px, py, s.r, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    }

    let raf = 0;
    function loop(now) {
      draw(now);
      raf = requestAnimationFrame(loop);
    }

    resize();
    window.addEventListener('resize', resize, {passive: true});
    if (!reduced.matches) {
      if (matchMedia('(pointer: fine)').matches) {
        host.addEventListener('pointermove', e => {
          const rect = host.getBoundingClientRect();
          tx = (e.clientX / rect.width - 0.5) * -18;
          ty = ((e.clientY - rect.top) / rect.height - 0.5) * -12;
        }, {passive: true});
        host.addEventListener('pointerleave', () => { tx = 0; ty = 0; });
      }
      raf = requestAnimationFrame(loop);
      document.addEventListener('visibilitychange', () => {
        if (document.hidden) cancelAnimationFrame(raf);
        else raf = requestAnimationFrame(loop);
      });
    }
  }

  function initSpotlights() {
    if (reduced.matches || !matchMedia('(pointer: fine)').matches) return;
    const selector = '.planet-card, .event-card, .showcase-tile, .lab-panel';
    document.addEventListener('pointermove', e => {
      const card = e.target.closest(selector);
      if (!card) return;
      const rect = card.getBoundingClientRect();
      card.style.setProperty('--mx', `${(e.clientX - rect.left).toFixed(1)}px`);
      card.style.setProperty('--my', `${(e.clientY - rect.top).toFixed(1)}px`);
    }, {passive: true});
  }

  function initReveal() {
    if (reduced.matches || typeof IntersectionObserver === 'undefined') return;
    const targets = [...document.querySelectorAll('.section, .chapter-block, .chapter-photo, .edition-panel')];
    if (!targets.length) return;
    const io = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      }
    }, {rootMargin: '0px 0px -6% 0px', threshold: 0.04});
    for (const el of targets) {
      const rect = el.getBoundingClientRect();
      if (rect.top < window.innerHeight * 0.92) continue;
      el.classList.add('reveal');
      io.observe(el);
    }
  }

  function showSearch() {
    const trigger = document.querySelector('[data-search]');
    if (!trigger || !window.ATLAS_INDEX || typeof HTMLDialogElement === 'undefined') return;
    if (!trigger.querySelector('kbd')) {
      const kbd = document.createElement('kbd');
      kbd.textContent = navigator.platform?.includes('Mac') ? '⌘K' : 'Ctrl K';
      trigger.append(kbd);
    }
    const dialog = document.createElement('dialog');
    dialog.className = 'search-dialog';
    dialog.setAttribute('aria-labelledby','search-title');
    dialog.innerHTML = `<div class="search-head"><p class="section-index"><span>⌕</span> / НАВИГАЦИЯ</p><h2 id="search-title">Найти в атласе<span class="period">.</span></h2><button type="button" class="close" aria-label="Закрыть поиск">×</button><label class="sr-only" for="atlas-query">Поисковый запрос</label><input type="search" id="atlas-query" placeholder="Например, Титан, Кассини, пульсар или 1969" autocomplete="off"><p class="search-status" role="status"></p></div><ul class="search-results" id="atlas-results"></ul>`;
    document.body.append(dialog);
    trigger.setAttribute('aria-haspopup','dialog');
    const field = dialog.querySelector('input');
    const results = dialog.querySelector('ul');
    const status = dialog.querySelector('[role="status"]');
    const clean = text => text.toLowerCase().replaceAll('ё','е');
    function render() {
      const query = clean(field.value.trim());
      const terms = query.split(/\s+/).filter(Boolean);
      const rows = window.ATLAS_INDEX.filter(([,category,title,deck,tags]) => terms.every(term => clean(`${category} ${title} ${deck} ${tags}`).includes(term)));
      rows.sort((a,b) => Number(clean(b[2]).startsWith(query)) - Number(clean(a[2]).startsWith(query)));
      status.textContent = rows.length ? `Найдено: ${rows.length}` : 'Ничего не найдено. Попробуйте другое слово.';
      results.replaceChildren(...rows.map(([url,category,title,deck]) => {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = root + url;
        for (const [tag,text] of [['small',category],['strong',title],['span',deck]]) {
          const item = document.createElement(tag); item.textContent = text; a.append(item);
        }
        li.append(a); return li;
      }));
      results.scrollTop = 0;
    }
    let previous;
    function open() {
      if (dialog.open) return;
      previous = document.activeElement;
      field.value = ''; render(); dialog.showModal(); field.focus();
    }
    trigger.addEventListener('click',open);
    dialog.querySelector('.close').addEventListener('click',() => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close',() => previous?.focus());
    field.addEventListener('input',render);
    field.addEventListener('keydown',event => {
      if (event.key !== 'ArrowDown' && event.key !== 'Enter') return;
      const first = results.querySelector('a');
      if (!first) return;
      event.preventDefault();
      if (event.key === 'Enter') first.click(); else first.focus();
    });
    document.addEventListener('keydown',event => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') { event.preventDefault(); open(); }
    });
  }

  function orbits() {
    const panel = document.querySelector('[data-orbits]');
    if (!panel || !window.ATLAS_ORBITS) return;
    const play=panel.querySelector('#orbit-play'), reset=panel.querySelector('#orbit-reset'), speed=panel.querySelector('#orbit-speed');
    const range=panel.querySelector('#orbit-time'), output=panel.querySelector('#orbit-days'), info=panel.querySelector('#world-readout');
    const group=panel.querySelector('#worlds'), buttons=[...panel.querySelectorAll('[data-world]')], tracks=[...panel.querySelectorAll('[data-track]')];
    const radii=tracks.map(track=>Number(track.getAttribute('r')));
    const phase=[.2,2.6,4.1,1.5,5.6,3.38,5,2.2];
    const dots=window.ATLAS_ORBITS.map((row,i)=>{
      const circle=document.createElementNS('http://www.w3.org/2000/svg','circle');
      circle.setAttribute('r',String([4,5,6,5,10,9,7,7][i])); circle.setAttribute('fill',row[2]);
      circle.classList.add('world-dot'); const title=document.createElementNS(circle.namespaceURI,'title'); title.textContent=row[1]; circle.append(title);
      circle.addEventListener('click',()=>select(i)); group.append(circle); return circle;
    });
    let day=0, selected=2, running=false, frame=0, last=null;
    function select(i) {
      selected=i;
      const [slug,name,,period,distance]=window.ATLAS_ORBITS[i];
      buttons.forEach((button,n)=>button.setAttribute('aria-pressed',String(i===n)));
      tracks.forEach((track,n)=>track.classList.toggle('active',n===i));
      dots.forEach((dot,n)=>dot.classList.toggle('active',n===i));
      const h=document.createElement('h2'), p=document.createElement('p'), a=document.createElement('a');
      h.textContent=name; p.textContent=`Среднее расстояние: ${number.format(distance)} а. е. · Год: ${number.format(period)} суток`;
      a.className='text-link'; a.href=root+`planets/${slug}.html`; a.textContent='Открыть главу ↗'; info.replaceChildren(h,p,a);
    }
    function draw() {
      dots.forEach((dot,i)=>{
        const angle=phase[i]+Math.PI*2*day/window.ATLAS_ORBITS[i][3];
        dot.setAttribute('cx',(320+Math.cos(angle)*radii[i]).toFixed(2));
        dot.setAttribute('cy',(270+Math.sin(angle)*radii[i]).toFixed(2));
      });
      const rounded=Math.floor(day);
      if (Number(range.value)!==rounded) range.value=rounded;
      const label=`${number.format(rounded)} суток`;
      if (output.textContent!==label) output.textContent=label;
    }
    function stop() { running=false; cancelAnimationFrame(frame); last=null; play.setAttribute('aria-pressed','false'); play.textContent='▶ Запустить'; }
    function tick(now) {
      if (!running) return;
      if (last!==null) day=Math.min(Number(range.max),day+Math.min(now-last,100)/1000*Number(speed.value));
      last=now; draw();
      if (day>=Number(range.max)) stop(); else frame=requestAnimationFrame(tick);
    }
    play.addEventListener('click',()=>{
      if (running) { stop(); return; }
      if (day>=Number(range.max)) day=0;
      running=true; play.setAttribute('aria-pressed','true'); play.textContent='Ⅱ Пауза'; frame=requestAnimationFrame(tick);
    });
    reset.addEventListener('click',()=>{stop(); day=0; draw();});
    range.addEventListener('input',()=>{stop(); day=Number(range.value); draw();});
    buttons.forEach((button,i)=>button.addEventListener('click',()=>select(i)));
    document.addEventListener('visibilitychange',()=>{if(document.hidden) stop();});
    select(selected); draw();
  }

  function motion() {
    const hero = document.querySelector('.hero');
    if (!hero || reduced.matches || !matchMedia('(pointer: fine)').matches) return;
    let frame;
    hero.addEventListener('pointermove', event => {
      if (reduced.matches || event.pointerType === 'touch') return;
      const rect = hero.getBoundingClientRect();
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        hero.style.setProperty('--orbit-x', `${(event.clientX / rect.width - .5)*22}px`);
        hero.style.setProperty('--orbit-y', `${((event.clientY - rect.top) / rect.height - .5)*16}px`);
      });
    });
    hero.addEventListener('pointerleave', () => { cancelAnimationFrame(frame); hero.style.removeProperty('--orbit-x'); hero.style.removeProperty('--orbit-y'); });
  }

  function library() {
    const buttons = [...document.querySelectorAll('[data-shelf-filter]')];
    const cards = [...document.querySelectorAll('[data-shelf]')];
    const status = document.querySelector('#shelf-status');
    if (!status) return;
    buttons.forEach(button => button.addEventListener('click', () => {
      const filter = button.dataset.shelfFilter;
      buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      cards.forEach(card => { card.hidden = filter !== 'Все' && card.dataset.shelf !== filter; });
      status.textContent = `Показано: ${cards.filter(card => !card.hidden).length} из ${cards.length}`;
    }));
  }

  function readingProgress() {
    if (!document.querySelector('.reader, .field-notes')) return;
    const bar = document.createElement('div');
    bar.className = 'reading-progress'; bar.setAttribute('aria-hidden', 'true');
    document.body.append(bar);
    let frame = 0;
    const update = () => {
      const height = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.setProperty('--read', String(height > 0 ? Math.max(0, Math.min(1, window.scrollY / height)) : 0));
      frame = 0;
    };
    const schedule = () => { if (!frame) frame = requestAnimationFrame(update); };
    window.addEventListener('scroll', schedule, {passive:true});
    window.addEventListener('resize', schedule); update();
  }

  highlightNav();
  initStarfield();
  initSpotlights();
  initReveal();
  showSearch();
  orbits();
  motion();
  library();
  readingProgress();
})();
