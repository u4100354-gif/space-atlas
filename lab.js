(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const number = new Intl.NumberFormat('ru-RU', {maximumFractionDigits: 2});
  const compact = new Intl.NumberFormat('ru-RU', {maximumFractionDigits: 1});
  const c = 299792.458;
  const year = 365.25 * 86400;

  const duration = seconds => {
    if (seconds > 0 && seconds < 0.001) return `${number.format(seconds * 1e6)} мкс`;
    if (seconds > 0 && seconds < 1) return `${number.format(seconds * 1000)} мс`;
    if (seconds >= year * 1e6) return `${compact.format(seconds / (year * 1e6))} млн лет`;
    if (seconds >= year * 1000) return `${compact.format(seconds / (year * 1000))} тыс. лет`;
    const units = [[year, 'лет'], [86400, 'сут.'], [3600, 'ч'], [60, 'мин'], [1, 'с']];
    const [scale, unit] = units.find(([s]) => seconds >= s) || units[4];
    return `${number.format(seconds / scale)} ${unit}`;
  };

  // 1. Scale comparator
  const scaleLab = document.querySelector('[data-scale-lab]');
  if (scaleLab) {
    const pickers = ['a', 'b'].map(key => ({
      select: byId(`world-${key}`), disc: byId(`disc-${key}`),
      label: byId(`disc-label-${key}`), link: byId(`world-link-${key}`)
    }));
    const update = () => {
      const sizes = pickers.map(({select}) => Number(select.value));
      const max = Math.max(...sizes);
      const summaries = pickers.map(({select, disc, label, link}, index) => {
        const option = select.options[select.selectedIndex];
        const radius = Math.max(1.5, 84 * sizes[index] / max);
        disc.setAttribute('r', radius);
        disc.setAttribute('cy', 176 - radius);
        disc.setAttribute('fill', option.dataset.color);
        label.textContent = option.textContent;
        link.href = option.dataset.link;
        link.textContent = `Читать: ${option.textContent} ↗`;
        return `${option.textContent}: ${number.format(sizes[index])} км`;
      });
      const comparison = sizes[0] === sizes[1] ? 'Диаметры равны.' : `Отношение большего диаметра к меньшему: ${number.format(max / Math.min(...sizes))} : 1.`;
      byId('diameter-result').textContent = `${summaries.join(' · ')}. ${comparison}`;
    };
    pickers.forEach(({select}) => select.addEventListener('change', update));
    update();
  }

  // 2. Signal latency
  if (document.querySelector('[data-signal-lab]')) {
    const preset = byId('signal-preset');
    const field = byId('signal-km');
    const update = () => {
      const km = field.valueAsNumber;
      const valid = field.validity.valid && Number.isFinite(km);
      field.setAttribute('aria-invalid', String(!valid));
      byId('signal-one').textContent = valid ? duration(km / c) : 'Введите расстояние';
      byId('signal-round').textContent = valid ? duration(2 * km / c) : '—';
    };
    preset.addEventListener('change', () => {
      if (preset.value === 'custom') { field.focus(); return; }
      field.value = preset.value;
      update();
    });
    field.addEventListener('input', () => { preset.value = 'custom'; update(); });
    update();
  }

  // 3. Weight & Age Matrix across worlds
  const matrixHost = document.querySelector('[data-gravity-matrix]');
  if (matrixHost) {
    const worlds = [
      {name: 'Меркурий', g: 0.38, yr: 0.241, color: '#c7ae9d'},
      {name: 'Венера', g: 0.90, yr: 0.615, color: '#edb478'},
      {name: 'Земля', g: 1.00, yr: 1.000, color: '#76c4ea'},
      {name: 'Луна', g: 0.165, yr: 1.000, color: '#c8baca'},
      {name: 'Марс', g: 0.38, yr: 1.881, color: '#ee9a75'},
      {name: 'Юпитер', g: 2.53, yr: 11.86, color: '#e2bd9d'},
      {name: 'Сатурн', g: 1.07, yr: 29.45, color: '#efa983'},
      {name: 'Титан', g: 0.14, yr: 29.45, color: '#f2b06b'},
      {name: 'Уран', g: 0.89, yr: 84.02, color: '#a9d9d2'},
      {name: 'Нептун', g: 1.14, yr: 164.8, color: '#9eacef'},
      {name: 'Плутон', g: 0.063, yr: 247.9, color: '#e6b59c'}
    ];
    const massInput = byId('matrix-mass');
    const ageInput = byId('matrix-age');
    const massOut = byId('matrix-mass-out');
    const ageOut = byId('matrix-age-out');
    const grid = byId('weight-matrix-grid');

    const renderMatrix = () => {
      const m = Number(massInput.value);
      const a = Number(ageInput.value);
      massOut.textContent = `${m} кг`;
      ageOut.textContent = `${a} лет`;
      grid.innerHTML = worlds.map(w => {
        const wKg = compact.format(m * w.g);
        const localAge = a / w.yr;
        const ageStr = localAge < 1 ? `${number.format(localAge)} г.` : `${compact.format(localAge)} л.`;
        const barPct = Math.min(100, (w.g / 2.53) * 100).toFixed(1);
        return `<article class="weight-card" style="--world-color:${w.color}">
          <div class="weight-card-head"><strong>${w.name}</strong><span>${w.g} g</span></div>
          <div class="weight-metrics"><span>${wKg} кгс</span><span>${ageStr}</span></div>
          <div class="weight-bar-track"><div class="weight-bar-fill" style="width:${barPct}%"></div></div>
        </article>`;
      }).join('');
    };
    massInput.addEventListener('input', renderMatrix);
    ageInput.addEventListener('input', renderMatrix);
    renderMatrix();
  }

  // 4. Cosmic Distance & Travel Scale
  const distHost = document.querySelector('[data-distance-lab]');
  if (distHost) {
    const targets = [
      {name: 'Луна', km: 384400, note: '384 400 км', color: '#c8baca'},
      {name: 'Солнце', km: 149597871, note: '1 а. е.', color: '#ffcb77'},
      {name: 'Марс (средн.)', km: 225000000, note: '1,5 а. е.', color: '#ee9a75'},
      {name: 'Юпитер', km: 778500000, note: '5,2 а. е.', color: '#e2bd9d'},
      {name: 'Сатурн', km: 1433500000, note: '9,6 а. е.', color: '#efa983'},
      {name: 'Плутон', km: 5906000000, note: '39,5 а. е.', color: '#e6b59c'},
      {name: 'Вояджер-1', km: 24800000000, note: '≈ 166 а. е.', color: '#d5a688'},
      {name: 'Проксима Центавра', km: 40111177980000, note: '4,24 св. года', color: '#7fd8b8'}
    ];
    const mode = byId('travel-mode');
    const scale = byId('distance-scale');
    const list = byId('distance-list');

    const renderDist = () => {
      const speed = Number(mode.value);
      const isLog = scale.value === 'log';
      const maxLog = Math.log10(targets[targets.length - 1].km);
      const minLog = Math.log10(targets[0].km) - 0.4;
      const linearCap = 24800000000;
      list.innerHTML = targets.map(t => {
        const pct = isLog
          ? Math.max(4, ((Math.log10(t.km) - minLog) / (maxLog - minLog)) * 100)
          : Math.min(100, Math.max(1.2, (t.km / linearCap) * 100));
        return `<div class="distance-row" style="--world-color:${t.color}">
          <strong>${t.name}</strong>
          <div class="distance-track"><div class="distance-fill" style="width:${pct.toFixed(1)}%"></div></div>
          <div class="distance-meta"><b>${duration(t.km / speed)}</b>${t.note}</div>
        </div>`;
      }).join('');
    };
    mode.addEventListener('change', renderDist);
    scale.addEventListener('change', renderDist);
    renderDist();
  }

  // 5. Interactive Constellation Planetarium Canvas
  const skyHost = document.querySelector('[data-sky-lab]');
  if (skyHost) {
    const canvas = byId('sky-canvas');
    const ctx = canvas.getContext('2d');
    const linesToggle = byId('sky-lines');
    const seasonBtns = [...skyHost.querySelectorAll('[data-sky-season]')];

    const SEASONS = {
      winter: {
        stars: [
          {id:'sirius', name:'Сириус', con:'Большой Пёс', dist:'8,6 св. лет', mag:'−1,46 m', spec:'A1V', x:0.62, y:0.78, r:6.2, color:'#dceaff', desc:'Ярчайшая звезда ночного неба Земли. Двойная система из горячей звезды главной последовательности и плотного белого карлика.'},
          {id:'betelgeuse', name:'Бетельгейзе', con:'Орион', dist:'≈ 550 св. лет', mag:'+0,42 m', spec:'M1-2 Ia', x:0.39, y:0.41, r:5.4, color:'#ffaa7b', desc:'Красный сверхгигант в плече Ориона. Если поместить его в центр Солнечной системы, его внешние слои поглотили бы орбиту Марса.'},
          {id:'rigel', name:'Ригель', con:'Орион', dist:'≈ 860 св. лет', mag:'+0,13 m', spec:'B8Ia', x:0.49, y:0.64, r:5.6, color:'#b8d6ff', desc:'Голубой сверхгигант, светящийся в десятки тысяч раз ярче Солнца. Подсвечивает близлежащую туманность Голова Ведьмы.'},
          {id:'bellatrix', name:'Беллатрикс', con:'Орион', dist:'250 св. лет', mag:'+1,64 m', spec:'B2III', x:0.48, y:0.43, r:3.6, color:'#cde0ff', desc:'Бело-голубой гигант в западном плече Ориона — один из ключевых ориентиров зимнего неба.'},
          {id:'alnilam', name:'Альнилам', con:'Орион', dist:'≈ 2 000 св. лет', mag:'+1,69 m', spec:'B0Ia', x:0.44, y:0.53, r:3.8, color:'#d6e8ff', desc:'Центральная звезда знаменитого Пояса Ориона — мощнейший голубой сверхгигант.'},
          {id:'aldebaran', name:'Альдебаран', con:'Телец', dist:'65 св. лет', mag:'+0,86 m', spec:'K5III', x:0.68, y:0.36, r:5.0, color:'#ffbd84', desc:'Оранжевый гигант — «глаз» Тельца. На небе он проецируется рядом со скоплением Гиады, хотя на самом деле вдвое ближе.'},
          {id:'capella', name:'Капелла', con:'Возничий', dist:'43 св. года', mag:'+0,08 m', spec:'G8III + G0III', x:0.33, y:0.18, r:5.2, color:'#ffe8a8', desc:'Шестая по яркости звезда неба. Представляет собой сложную систему из двух пар звёзд, включая два жёлтых гиганта.'},
          {id:'procyon', name:'Процион', con:'Малый Пёс', dist:'11,5 св. лет', mag:'+0,34 m', spec:'F5IV-V', x:0.25, y:0.64, r:4.8, color:'#fff4dc', desc:'Одна из ближайших к Солнцу ярких звёзд. Вместе с Сириусом и Бетельгейзе образует Зимний треугольник.'},
          {id:'polaris', name:'Полярная', con:'Малая Медведица', dist:'≈ 433 св. года', mag:'+1,98 m', spec:'F7Ib', x:0.14, y:0.16, r:4.2, color:'#fff2cc', desc:'Сверхгигант-цефеида менее чем в градусе от северного полюса мира. Главный навигационный маяк Северного полушария.'}
        ],
        lines: [
          ['betelgeuse','bellatrix'], ['betelgeuse','alnilam'], ['bellatrix','alnilam'],
          ['alnilam','rigel'], ['betelgeuse','procyon'], ['procyon','sirius'],
          ['betelgeuse','sirius'], ['aldebaran','bellatrix'], ['capella','aldebaran']
        ]
      },
      summer: {
        stars: [
          {id:'vega', name:'Вега', con:'Лира', dist:'25 св. лет', mag:'+0,03 m', spec:'A0V', x:0.46, y:0.26, r:5.8, color:'#d6e8ff', desc:'Эталон нулевой звёздной величины и вершина Летне-осеннего треугольника. Из-за прецессии станет Полярной звездой через 12 000 лет.'},
          {id:'deneb', name:'Денеб', con:'Лебедь', dist:'≈ 2 600 св. лет', mag:'+1,25 m', spec:'A2Ia', x:0.26, y:0.31, r:4.8, color:'#e4f0ff', desc:'Один из самых далёких и мощных сверхгигантов, видимых невооружённым глазом. Светит примерно в 200 000 раз ярче Солнца.'},
          {id:'altair', name:'Альтаир', con:'Орёл', dist:'16,7 св. лет', mag:'+0,76 m', spec:'A7V', x:0.41, y:0.62, r:5.1, color:'#edf4ff', desc:'Быстро вращающаяся звезда — один оборот занимает всего 9 часов, из-за чего она заметно сплюснута у полюсов.'},
          {id:'arcturus', name:'Арктур', con:'Волопас', dist:'36,7 св. лет', mag:'−0,05 m', spec:'K1.5III', x:0.75, y:0.34, r:5.6, color:'#ffbe7d', desc:'Ярчайшая звезда Северного полушария неба. Старый оранжевый гигант, движущийся по крутой орбите сквозь диск Галактики.'},
          {id:'antares', name:'Антарес', con:'Скорпион', dist:'≈ 550 св. лет', mag:'+0,96 m', spec:'M1.5Iab', x:0.69, y:0.77, r:5.2, color:'#ff8c66', desc:'«Соперник Марса» — красный сверхгигант в сердце Скорпиона, чей диаметр в сотни раз превышает солнечный.'},
          {id:'spica', name:'Спика', con:'Дева', dist:'250 св. лет', mag:'+0,97 m', spec:'B1III-IV', x:0.84, y:0.61, r:4.6, color:'#b8d6ff', desc:'Тесная двойная система из двух горячих голубых звёзд, обращающихся вокруг друг друга всего за четверо суток.'},
          {id:'polaris2', name:'Полярная', con:'Малая Медведица', dist:'≈ 433 св. года', mag:'+1,98 m', spec:'F7Ib', x:0.16, y:0.15, r:4.2, color:'#fff2cc', desc:'Сверхгигант-цефеида у северного полюса мира. Остаётся на месте, пока остальные созвездия совершают суточный круг.'}
        ],
        lines: [
          ['vega','deneb'], ['deneb','altair'], ['altair','vega'],
          ['arcturus','spica'], ['spica','antares'], ['arcturus','vega']
        ]
      }
    };

    const bgStars = Array.from({length: 130}, (_, i) => ({
      x: ((i * 7919 + 104729) % 1000) / 1000,
      y: ((i * 6271 + 49297) % 1000) / 1000,
      r: 0.5 + (i % 4) * 0.3,
      a: 0.16 + (i % 7) * 0.08
    }));

    let season = 'winter';
    let selected = SEASONS.winter.stars[0];

    function showStar(star) {
      selected = star;
      byId('star-name').textContent = star.name;
      byId('star-desc').textContent = star.desc;
      byId('star-const').textContent = star.con;
      byId('star-dist').textContent = star.dist;
      byId('star-mag').textContent = star.mag;
      byId('star-spec').textContent = star.spec;
      renderSky();
    }

    function renderSky() {
      const w = canvas.width, h = canvas.height;
      ctx.clearRect(0, 0, w, h);

      // Subtle celestial grid
      ctx.strokeStyle = 'rgba(186, 204, 238, 0.08)';
      ctx.lineWidth = 1;
      for (const r of [120, 220, 320]) {
        ctx.beginPath(); ctx.arc(w / 2, h / 2, r, 0, Math.PI * 2); ctx.stroke();
      }

      // Background faint stars
      for (const s of bgStars) {
        ctx.fillStyle = `rgba(225, 235, 255, ${s.a})`;
        ctx.beginPath(); ctx.arc(s.x * w, s.y * h, s.r, 0, Math.PI * 2); ctx.fill();
      }

      const data = SEASONS[season];
      const byStarId = Object.fromEntries(data.stars.map(s => [s.id, s]));

      // Constellation lines
      if (linesToggle.checked) {
        ctx.strokeStyle = 'rgba(169, 217, 210, 0.34)';
        ctx.lineWidth = 1.25;
        ctx.setLineDash([4, 5]);
        for (const [a, b] of data.lines) {
          const sa = byStarId[a], sb = byStarId[b];
          if (!sa || !sb) continue;
          ctx.beginPath(); ctx.moveTo(sa.x * w, sa.y * h); ctx.lineTo(sb.x * w, sb.y * h); ctx.stroke();
        }
        ctx.setLineDash([]);
      }

      // Featured stars
      for (const s of data.stars) {
        const sx = s.x * w, sy = s.y * h;
        const active = selected && selected.id === s.id;
        const grad = ctx.createRadialGradient(sx, sy, 0, sx, sy, s.r * (active ? 4.2 : 2.8));
        grad.addColorStop(0, s.color);
        grad.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = grad;
        ctx.beginPath(); ctx.arc(sx, sy, s.r * (active ? 4.2 : 2.8), 0, Math.PI * 2); ctx.fill();

        if (active) {
          ctx.strokeStyle = '#e8a87c';
          ctx.lineWidth = 1.5;
          ctx.beginPath(); ctx.arc(sx, sy, s.r + 8, 0, Math.PI * 2); ctx.stroke();
        }

        ctx.fillStyle = s.color;
        ctx.beginPath(); ctx.arc(sx, sy, s.r, 0, Math.PI * 2); ctx.fill();

        ctx.font = active ? '600 13px Inter, system-ui, sans-serif' : '500 12px Inter, system-ui, sans-serif';
        ctx.fillStyle = active ? '#f6c7a4' : 'rgba(244, 239, 230, 0.85)';
        ctx.fillText(s.name, sx + s.r + 9, sy + 4);
      }
    }

    canvas.addEventListener('click', e => {
      const rect = canvas.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width;
      const y = (e.clientY - rect.top) / rect.height;
      let nearest = null, best = 0.08;
      for (const s of SEASONS[season].stars) {
        const d = Math.hypot(s.x - x, s.y - y);
        if (d < best) { best = d; nearest = s; }
      }
      if (nearest) showStar(nearest);
    });

    seasonBtns.forEach(btn => btn.addEventListener('click', () => {
      season = btn.dataset.skySeason;
      seasonBtns.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      showStar(SEASONS[season].stars[0]);
    }));
    linesToggle.addEventListener('change', renderSky);
    showStar(selected);
  }
})();
