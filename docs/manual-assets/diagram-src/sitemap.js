
document.querySelectorAll('.panel').forEach(panel => {
  const svg = panel.querySelector('svg.wires');
  const sr = svg.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${sr.width} ${sr.height}`);
  const root = panel.querySelector('.root').getBoundingClientRect();
  const sx = root.left - sr.left + root.width / 2;
  const sy = root.bottom - sr.top;
  let paths = '';
  panel.querySelectorAll('.card').forEach(card => {
    const cr = card.getBoundingClientRect();
    const cx = cr.left - sr.left + cr.width / 2;
    const cy = cr.top - sr.top;
    const mid = sy + (cy - sy) * 0.55;
    paths += `<path d="M${sx} ${sy} V${mid} H${cx} V${cy}" />`;
  });
  svg.innerHTML = `<g stroke="#b3924f" stroke-width="2" fill="none">${paths}</g>`;
});
