'use strict';
const slider = document.querySelector('#weight');
if (slider) {
  const earth = document.querySelector('#earth-mass');
  const local = document.querySelector('#local-weight');
  const format = new Intl.NumberFormat('ru-RU', {maximumFractionDigits: 1});
  const update = () => {
    earth.textContent = `${slider.value} кг`;
    local.textContent = `${format.format(Number(slider.value) * Number(slider.dataset.gravity))} кгс`;
  };
  slider.addEventListener('input', update);
  update();
}
