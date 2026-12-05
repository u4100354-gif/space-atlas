'use strict';
const filters = [...document.querySelectorAll('[data-filter]')];
const cards = [...document.querySelectorAll('#planet-grid [data-group]')];
const count = document.querySelector('#count');
function applyFilter(group) {
  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === group)));
  cards.forEach(card => { card.hidden = group !== 'all' && card.dataset.group !== group; });
  count.textContent = `Показано планет: ${cards.filter(card => !card.hidden).length} из ${cards.length}.`;
}
filters.forEach(button => button.addEventListener('click', () => applyFilter(button.dataset.filter)));
