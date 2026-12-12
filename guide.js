(() => {
  'use strict';
  const query = document.getElementById('term-query');
  const topic = document.getElementById('term-topic');
  if (query) {
    const cards = [...document.querySelectorAll('.term')];
    const norm = s => s.toLowerCase().replaceAll('ё', 'е');
    const filter = () => {
      let count = 0;
      for (const card of cards) {
        const ok = norm(card.textContent).includes(norm(query.value.trim())) && (!topic.value || card.dataset.topic === topic.value);
        card.hidden = !ok;
        if (ok) count++;
      }
      document.getElementById('term-count').textContent = `Найдено: ${count} из ${cards.length}`;
    };
    query.addEventListener('input', filter);
    topic.addEventListener('change', filter);
    filter();
  }

  const form = document.getElementById('quiz-form');
  if (form) {
    const score = document.getElementById('quiz-score');
    const questions = [...form.querySelectorAll('fieldset')];
    const filterBtns = [...form.querySelectorAll('[data-quiz-filter]')];
    const progressText = document.getElementById('quiz-progress-text');
    const progressFill = document.getElementById('quiz-progress-fill');

    const visibleQuestions = () => questions.filter(q => !q.hidden);

    const updateProgress = () => {
      const visible = visibleQuestions();
      const answered = visible.filter(q => q.querySelector(':checked')).length;
      if (progressText) progressText.textContent = `Отвечено: ${answered} из ${visible.length}`;
      if (progressFill) progressFill.style.width = `${visible.length ? (answered / visible.length) * 100 : 0}%`;
    };

    filterBtns.forEach(btn => btn.addEventListener('click', () => {
      const mode = btn.dataset.quizFilter;
      filterBtns.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      questions.forEach(q => {
        const show = mode === 'all' || q.dataset.quizTheme === mode;
        q.hidden = !show;
        q.querySelectorAll('input').forEach(inp => { inp.disabled = !show; });
      });
      score.textContent = '';
      updateProgress();
    }));

    form.addEventListener('change', updateProgress);

    form.addEventListener('submit', event => {
      event.preventDefault();
      const visible = visibleQuestions();
      let total = 0;
      visible.forEach(q => {
        const checked = q.querySelector(':checked');
        const correct = checked && checked.value === '1';
        total += Number(correct);
        q.dataset.result = correct ? 'yes' : 'no';
        q.querySelector('.quiz-explanation').hidden = false;
      });
      const pct = Math.round((total / visible.length) * 100);
      score.textContent = `Ваш результат: ${total} из ${visible.length} (${pct}%)`;
    });

    form.addEventListener('reset', () => {
      score.textContent = '';
      questions.forEach(q => {
        delete q.dataset.result;
        q.querySelector('.quiz-explanation').hidden = true;
      });
      requestAnimationFrame(updateProgress);
    });

    updateProgress();
  }
})();
