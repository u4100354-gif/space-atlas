'use strict';
(() => {
  const dialog = document.querySelector('#frame-viewer');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const image = dialog.querySelector('img');
  const title = dialog.querySelector('#frame-title');
  const file = dialog.querySelector('[data-file]');
  const position = dialog.querySelector('[data-position]');
  const prev = dialog.querySelector('[data-prev]');
  const next = dialog.querySelector('[data-next]');
  const links = [...document.querySelectorAll('[data-frame]')];
  let visible = [], index = -1, origin;
  function show(i) {
    if (i < 0 || i >= visible.length) return;
    index = i;
    const link = visible[i];
    image.src = file.href = link.href;
    title.textContent = link.querySelector('img').alt;
    position.textContent = `${i + 1} / ${visible.length}`;
    prev.disabled = i === 0;
    next.disabled = i === visible.length - 1;
    if (document.activeElement === prev && prev.disabled) next.focus();
    if (document.activeElement === next && next.disabled) prev.focus();
  }
  links.forEach(link => link.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    visible = links.filter(item => !item.closest('[data-shelf]').hidden);
    origin = link;
    show(visible.indexOf(link));
    dialog.showModal();
  }));
  prev.addEventListener('click', () => show(index - 1));
  next.addEventListener('click', () => show(index + 1));
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(index + (event.key === 'ArrowLeft' ? -1 : 1));
  });
  dialog.addEventListener('close', () => {
    image.removeAttribute('src');
    origin?.focus();
  });
})();
