'use strict';
(() => {
  const key = 'space-atlas:expeditions:v1:';
  function read(route) {
    try {
      const ids = JSON.parse(localStorage.getItem(key + route));
      return new Set(Array.isArray(ids) ? ids.filter(id => typeof id === 'string') : []);
    } catch { return new Set(); }
  }
  const route = document.querySelector('[data-exp-route]');
  if (route) {
    const id = route.dataset.expRoute;
    const stops = [...route.querySelectorAll('[data-exp-stop]')];
    const complete = read(id);
    const valid = new Set(stops.map(stop => stop.dataset.expStop));
    for (const id of complete) if (!valid.has(id)) complete.delete(id);
    const progress = route.querySelector('[data-exp-progress]');
    const count = route.querySelector('[data-exp-count]');
    const resume = route.querySelector('[data-exp-resume]');
    const render = (unsaved = false) => {
      const next = stops.find(stop => !complete.has(stop.dataset.expStop));
      progress.value = complete.size;
      count.textContent = `Пройдено ${complete.size} из ${stops.length}.` + (unsaved ? ' Отметки не сохранятся после закрытия страницы.' : '');
      resume.href = next ? '#' + next.id : '#reflection';
      resume.textContent = next ? (complete.size ? 'Продолжить маршрут' : 'К первой остановке') : 'К вопросу после маршрута';
    };
    for (const stop of stops) {
      const check = stop.querySelector('[data-exp-check]');
      const stopId = stop.dataset.expStop;
      check.checked = complete.has(stopId);
      check.addEventListener('change', () => {
        if (check.checked) complete.add(stopId);
        else complete.delete(stopId);
        let unsaved = false;
        try { localStorage.setItem(key + id, JSON.stringify([...complete])); }
        catch { unsaved = true; }
        render(unsaved);
      });
    }
    render();
    route.querySelectorAll('[data-exp-control]').forEach(control => { control.hidden = false; });
  }
  document.querySelectorAll('[data-exp-summary]').forEach(entry => {
    const id = entry.dataset.expSummary;
    const progress = read(id);
    const valid = entry.dataset.expStops.split(' ');
    const done = valid.filter(stop => progress.has(stop)).length;
    entry.querySelector('[data-exp-count]').textContent = `Пройдено ${done} из ${valid.length}`;
  });
})();
