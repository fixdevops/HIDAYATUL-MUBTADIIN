
(() => {
  const canvas = document.querySelector('.canvas');
  const svg = canvas.querySelector('svg.wires');
  const sr = svg.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${sr.width} ${sr.height}`);
  const st = canvas.querySelector('.store').getBoundingClientRect();
  const left = st.left - sr.left, right = st.right - sr.left, top = st.top - sr.top, bottom = st.bottom - sr.top;
  const cx = left + st.width / 2, cy = top + st.height / 2;
  let paths = '';
  canvas.querySelectorAll('.card').forEach(card => {
    const r = card.getBoundingClientRect();
    const ccy = r.top - sr.top + r.height / 2;
    if (r.bottom < st.top - 4) {
      paths += `<path d="M${cx} ${top} V${r.bottom - sr.top}" />`;
    } else if (r.top > st.bottom + 4) {
      paths += `<path d="M${cx} ${bottom} V${r.top - sr.top}" />`;
    } else if (r.right < st.left - 4) {
      const mx = r.right - sr.left + 28;
      paths += `<path d="M${left} ${cy} H${mx} V${ccy} H${r.right - sr.left}" />`;
    } else if (r.left > st.right + 4) {
      const mx = r.left - sr.left - 28;
      paths += `<path d="M${right} ${cy} H${mx} V${ccy} H${r.left - sr.left}" />`;
    }
  });
  svg.innerHTML = `<g stroke="#b3924f" stroke-width="2" fill="none">${paths}</g>`;
})();
