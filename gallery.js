'use strict';
(() => {
  const dialog = document.querySelector('#frame-viewer');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const image = dialog.querySelector('img');
  const title = dialog.querySelector('#frame-title');
  const caption = dialog.querySelector('[data-frame-caption]');
  const credit = dialog.querySelector('[data-frame-credit]');
  const chapter = dialog.querySelector('[data-frame-chapter]');
  const source = dialog.querySelector('[data-frame-source]');
  const file = dialog.querySelector('[data-file]');
  const position = dialog.querySelector('[data-position]');
  const prev = dialog.querySelector('[data-prev]');
  const next = dialog.querySelector('[data-next]');
  const copy = dialog.querySelector('[data-copy-link]');
  const fallback = dialog.querySelector('[data-share-fallback]');
  const shareInput = fallback.querySelector('input');
  const status = dialog.querySelector('[data-share-status]');
  const links = [...document.querySelectorAll('[data-frame]')];
  const cards = new Map(links.map(link => [link.closest('[data-shelf]').id, link]));
  let visible = [], index = -1, origin, shareRequest = 0;
  function resetShare() {
    shareRequest++;
    if (document.activeElement === shareInput) copy.focus();
    fallback.hidden = true;
    status.textContent = '';
  }
  function show(i) {
    if (i < 0 || i >= visible.length) return;
    resetShare();
    index = i;
    const link = visible[i];
    const card = link.closest('[data-shelf]');
    image.src = file.href = link.href;
    title.textContent = link.querySelector('img').alt;
    if (caption) {
      caption.textContent = card.querySelector('[data-card-caption]').textContent;
      credit.textContent = card.querySelector('[data-card-credit]').textContent;
      chapter.href = card.querySelector('[data-card-chapter]').href;
      source.href = card.querySelector('[data-card-source]').href;
    }
    dialog.scrollTop = 0;
    position.textContent = `${i + 1} / ${visible.length}`;
    prev.disabled = i === 0;
    next.disabled = i === visible.length - 1;
    if (document.activeElement === prev && prev.disabled) next.focus();
    if (document.activeElement === next && next.disabled) prev.focus();
  }
  function open(link) {
    visible = links.filter(item => !item.closest('[data-shelf]').hidden);
    if (!visible.includes(link)) {
      document.querySelector('[data-shelf-filter="Все"]').click();
      visible = links;
    }
    origin = link;
    show(visible.indexOf(link));
    if (!dialog.open) dialog.showModal();
  }
  function openFromHash() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const link = cards.get(id);
    if (link) open(link);
  }
  links.forEach(link => link.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    open(link);
  }));
  copy.addEventListener('click', async () => {
    const url = new URL(location.href);
    url.hash = visible[index].closest('[data-shelf]').id;
    resetShare();
    const request = shareRequest;
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(url.href);
      if (dialog.open && request === shareRequest) status.textContent = 'Ссылка скопирована.';
    } catch {
      if (!dialog.open || request !== shareRequest) return;
      fallback.hidden = false;
      shareInput.value = url.href;
      shareInput.focus();
      shareInput.select();
      status.textContent = 'Скопируйте ссылку из поля.';
    }
  });
  prev.addEventListener('click', () => show(index - 1));
  next.addEventListener('click', () => show(index + 1));
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(index + (event.key === 'ArrowLeft' ? -1 : 1));
  });
  dialog.addEventListener('close', () => {
    if (dialog.open) return;
    resetShare();
    image.removeAttribute('src');
    origin?.focus();
  });
  window.addEventListener('hashchange', openFromHash);
  openFromHash();
})();
