(() => {
  const viewer = document.querySelector('[data-work-viewer]');
  if (!viewer) return;
  const pages = JSON.parse(viewer.querySelector('[data-pages]').textContent);
  const select = viewer.querySelector('select');
  const image = viewer.querySelector('[data-page-image]');
  const pageLink = viewer.querySelector('[data-page-link]');
  const openLink = viewer.querySelector('[data-open-page]');
  const status = viewer.querySelector('[data-page-status]');
  const previous = viewer.querySelector('[data-previous]');
  const next = viewer.querySelector('[data-next]');
  const methodSteps = viewer.querySelectorAll('[data-viewer-step]');
  let current = 0;
  pages.forEach((page, index) => select.add(new Option(String(index + 1), String(index))));
  function show(index) {
    current = Math.max(0, Math.min(pages.length - 1, index));
    const page = pages[current];
    image.src = page.src;
    image.alt = page.alt;
    pageLink.href = page.src;
    pageLink.setAttribute('aria-label', `Open original page ${current + 1} at full size`);
    openLink.href = page.src;
    select.value = String(current);
    status.textContent = page.label;
    for (const step of methodSteps) {
      step.hidden = Number(step.dataset.viewerStep) !== page.step;
    }
    previous.disabled = current === 0;
    next.disabled = current === pages.length - 1;
    if (current + 1 < pages.length) {
      const preload = new Image();
      preload.src = pages[current + 1].src;
    }
  }
  select.addEventListener('change', () => show(Number(select.value)));
  previous.addEventListener('click', () => show(current - 1));
  next.addEventListener('click', () => show(current + 1));
  viewer.querySelectorAll('[data-viewer-controls]').forEach(element => { element.hidden = false; });
  show(0);
})();
