(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const number = new Intl.NumberFormat('ru-RU', {maximumFractionDigits: 2});
  const c = 299792.458;
  const year = 365.25 * 86400;
  const duration = seconds => {
    if (seconds > 0 && seconds < 0.001) return `${number.format(seconds * 1e6)} мкс`;
    if (seconds > 0 && seconds < 1) return `${number.format(seconds * 1000)} мс`;
    const units = [[year, 'г.'], [86400, 'сут.'], [3600, 'ч'], [60, 'мин'], [1, 'с']];
    const [scale, unit] = units.find(([scale]) => seconds >= scale) || units[4];
    return `${number.format(seconds / scale)} ${unit}`;
  };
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
        const radius = 84 * sizes[index] / max;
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
})();
