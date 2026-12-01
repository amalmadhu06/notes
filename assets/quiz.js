(function () {
  const KEY = 'notes-quiz:' + document.body.dataset.quiz;
  const qs = [...document.querySelectorAll('.q[data-ans]')];
  const status = document.getElementById('quiz-status');
  const submitBtn = document.getElementById('quiz-submit');
  const result = document.getElementById('quiz-result');
  const store = {
    get() { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } },
    set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* storage blocked: progress is not saved */ } },
  };
  const picked = q => { const i = q.querySelector('input:checked'); return i ? i.value : null; };
  function save(graded) {
    const v = {}; qs.forEach(q => { const p = picked(q); if (p) v[q.dataset.n] = p; });
    store.set({ answers: v, graded: !!graded });
  }
  function count() {
    const n = qs.filter(picked).length;
    status.textContent = n + ' of ' + qs.length + ' answered';
  }
  function grade() {
    let right = 0;
    qs.forEach(q => {
      const p = picked(q), ans = q.dataset.ans;
      q.classList.add('graded');
      q.classList.toggle('ok', p === ans);
      q.classList.toggle('bad', !!p && p !== ans);
      q.classList.toggle('skip', !p);
      q.querySelectorAll('input').forEach(i => {
        i.disabled = true;
        const l = i.closest('label');
        l.classList.toggle('is-right', i.value === ans);
        l.classList.toggle('is-wrong', i.checked && i.value !== ans);
      });
      const tag = q.querySelector('.verdict .tag');
      tag.textContent = p === ans ? 'Correct.' : (p ? 'Not quite. Answer: ' : 'Not answered. Answer: ') +
        (p === ans ? '' : q.dataset.ansLabel + '.');
      if (p === ans) right++;
    });
    document.getElementById('quiz-score').textContent = right + ' / ' + qs.length;
    result.classList.add('show');
    status.textContent = 'Score: ' + right + ' / ' + qs.length;
    submitBtn.disabled = true;
    save(true);
  }
  function reset() {
    qs.forEach(q => {
      q.classList.remove('graded', 'ok', 'bad', 'skip');
      q.querySelectorAll('input').forEach(i => {
        i.disabled = false; i.checked = false;
        i.closest('label').classList.remove('is-right', 'is-wrong');
      });
    });
    result.classList.remove('show');
    submitBtn.disabled = false;
    store.set({});
    count();
    document.getElementById('workbook').scrollIntoView({ behavior: 'smooth' });
  }
  submitBtn.addEventListener('click', () => {
    const left = qs.length - qs.filter(picked).length;
    if (left && !confirm(left + ' question(s) not answered. Submit anyway?')) return;
    grade();
    result.scrollIntoView({ behavior: 'smooth' });
  });
  document.getElementById('quiz-reset').addEventListener('click', () => {
    if (confirm('Clear all your answers for this chapter?')) reset();
  });
  document.addEventListener('change', e => { if (e.target.matches('.q input')) { count(); save(false); } });
  const saved = store.get();
  Object.entries(saved.answers || {}).forEach(([n, v]) => {
    const i = document.querySelector('.q[data-n="' + n + '"] input[value="' + v + '"]');
    if (i) i.checked = true;
  });
  count();
  if (saved.graded) grade();
})();
