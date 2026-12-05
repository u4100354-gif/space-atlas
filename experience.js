'use strict';
(() => {
  const root = document.currentScript.dataset.root;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const number = new Intl.NumberFormat('ru-RU', {maximumFractionDigits:2});
  function showSearch() {
    const trigger = document.querySelector('[data-search]');
    if (!trigger || !window.ATLAS_INDEX || typeof HTMLDialogElement === 'undefined') return;
    const dialog = document.createElement('dialog');
    dialog.className = 'search-dialog';
    dialog.setAttribute('aria-labelledby','search-title');
    dialog.innerHTML = `<div class="search-head"><p class="section-index"><span>⌕</span> / НАВИГАЦИЯ</p><h2 id="search-title">Найти в атласе<span class="period">.</span></h2><button type="button" class="close" aria-label="Закрыть поиск">×</button><label class="sr-only" for="atlas-query">Поисковый запрос</label><input type="search" id="atlas-query" placeholder="Например, Титан, 1969 или туманность" autocomplete="off"><p class="search-status" role="status"></p></div><ul class="search-results" id="atlas-results"></ul>`;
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
        hero.style.setProperty('--orbit-x', `${(event.clientX / rect.width - .5)*24}px`);
        hero.style.setProperty('--orbit-y', `${((event.clientY - rect.top) / rect.height - .5)*18}px`);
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
  showSearch(); orbits(); motion(); library(); readingProgress();
})();
