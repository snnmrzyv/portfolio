'use strict';
// app.js provides get(), all(), selectGroup() and navigation state.
const localize = (az, en) => document.documentElement.lang === 'az' ? az : en;
function markSelected(button) {
  button.parentElement.querySelectorAll('button').forEach(item => {
    item.setAttribute('aria-pressed', String(item === button));
  });
}

// Search also accepts Azerbaijani text typed on an English keyboard.
const fold = text => text.toLowerCase().normalize('NFD')
  .replace(/[\u0300-\u036f]/g, '').replaceAll('ə', 'e').replaceAll('ı', 'i');
const cards = all('.project').map(el => ({
  el, tags: el.dataset.tags.split(' '), terms: fold(el.dataset.terms)
}));
const searchBox = get('#find-project');
const more = get('.expand');
const initialCount = Number(window.firstCount)||6;
let filter = 'all';
let expanded = false;

function filterProjects() {
  const tokens = fold(searchBox.value.trim()).split(/\s+/);
  const limit = filter === 'all' && !searchBox.value.trim();
  let count = 0;
  for (const {el, tags, terms} of cards) {
    const match = (filter === 'all' || tags.includes(filter)) &&
      tokens.every(token => terms.includes(token));
    if (match) count++;
    el.hidden = !match || (limit && !expanded && count > initialCount);
  }
  get('#found').textContent = localize(count + ' layihə', count + ' projects');
  get('.empty-state').hidden = count > 0;
  more.hidden = !limit || count <= initialCount;
  more.setAttribute('aria-expanded', String(expanded));
  more.querySelector('span').textContent = expanded
    ? localize('Daha az göstər', 'Show less')
    : localize('Bütün layihələr (' + count + ')', 'All projects (' + count + ')');
  updateActive();
}
all('[data-filter]').forEach(button => button.addEventListener('click', () => {
  filter = button.dataset.filter;
  expanded = false;
  markSelected(button);
  filterProjects();
}));
searchBox.addEventListener('input', filterProjects);
get('#reset-search').addEventListener('click', () => {
  searchBox.value = '';
  get('[data-filter=all]').click();
  searchBox.focus();
});
more.addEventListener('click', () => {
  expanded = !expanded;
  filterProjects();
  if (expanded && cards[initialCount]) cards[initialCount].el.querySelector('button').focus({preventScroll:true});
  (expanded ? cards[initialCount].el : get('#projects')).scrollIntoView({block:'start'});
});
filterProjects();

// The document viewer steps through the active category, preserving the originals.
const viewer = get('#document-view');
const documents = all('.document');
let visibleDocs = documents;
let currentDoc = 0;
all('[data-kind]').forEach(button => button.addEventListener('click', () => {
  markSelected(button);
  const kind = button.dataset.kind;
  documents.forEach(item => item.hidden = kind !== 'all' && item.dataset.type !== kind);
}));
function showDocument(index) {
  currentDoc = (index + visibleDocs.length) % visibleDocs.length;
  const item = visibleDocs[currentDoc];
  const source = item.querySelector('img');
  const img = get('#document-image');
  img.className = source.className;
  img.alt = item.querySelector('strong').textContent;
  img.src = source.src;
  get('#document-open').href = source.src;
  get('#document-title').textContent = img.alt;
  get('#document-type').textContent = item.querySelector('.doc-kind').textContent;
  get('#document-desc').textContent = item.querySelector('.doc-desc').textContent;
  get('#document-pos').textContent = (currentDoc + 1) + ' / ' + visibleDocs.length;
  all('[data-step]').forEach(b => b.disabled = visibleDocs.length < 2);
  if (!viewer.open) viewer.showModal();
  viewer.scrollTop = 0;
}
documents.forEach(item => item.addEventListener('click', () => {
  visibleDocs = documents.filter(d => !d.hidden);
  showDocument(visibleDocs.indexOf(item));
}));
get('[data-diploma]')?.addEventListener('click', () => {
  visibleDocs = documents;
  showDocument(documents.findIndex(doc => doc.dataset.number === '10'));
});
all('[data-step]').forEach(b => b.addEventListener('click', () =>
  showDocument(currentDoc + Number(b.dataset.step))));
viewer.addEventListener('keydown', event => {
  if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') {
    event.preventDefault();
    showDocument(currentDoc + (event.key === 'ArrowRight' ? 1 : -1));
  }
});
viewer.querySelector('.close-btn').addEventListener('click', () => viewer.close());
viewer.addEventListener('click', event => { if (event.target === viewer) viewer.close(); });

// Project URLs and browser back/forward navigation.
function showCase(dialog) {
  dialog.showModal();
  dialog.querySelector('.dialog-scroll').scrollTop = 0;
}
function syncLocation() {
  const target = document.getElementById(location.hash.slice(1));
  const current = get('dialog[open]:not(#document-view):not(.reader)');
  if (viewer.open) viewer.close();
  if (current && current !== target) current.close();
  if (target?.matches('dialog:not(#document-view):not(.reader)') && target !== current) {
    get('#projects').scrollIntoView({behavior:'instant'});
    showCase(target);
  } else if (target?.classList.contains('entries')) {
    selectGroup(get('[aria-controls="' + target.id + '"]'));
    const parent = target.closest('section');
    requestAnimationFrame(() => parent.scrollIntoView({behavior:'instant'}));
  }
}
all('[data-case]').forEach(b => b.addEventListener('click', () => {
  history.pushState({project:b.dataset.case}, '', '#' + b.dataset.case);
  showCase(document.getElementById(b.dataset.case));
}));
all('dialog:not(#document-view):not(.reader)').forEach(dialog => {
  const close = () => {
    if (history.state?.project === dialog.id) history.back();
    else {
      dialog.close();
      history.replaceState({}, '', '#projects');
      get('#projects').scrollIntoView({behavior:'instant'});
    }
  };
  dialog.querySelector('.close-btn').addEventListener('click', close);
  dialog.addEventListener('cancel', e => { e.preventDefault(); close(); });
  dialog.addEventListener('click', e => { if (e.target === dialog) close(); });
});
addEventListener('hashchange', syncLocation);
all('.langs a').forEach(a => a.addEventListener('click', event => {
  if (a.hasAttribute('aria-current')) { event.preventDefault(); return; }
  const selectedPanel = document.getElementById(location.hash.slice(1));
  // Prefer the requested section while its content remains in view.
  const group = !selectedPanel?.hidden ? selectedPanel?.closest('section') : null;
  const groupBox = group?.getBoundingClientRect();
  const onGroup = groupBox && groupBox.top < innerHeight * .8 && groupBox.bottom > innerHeight * .4;
  const section = get('dialog[open]') || (onGroup && group) || chapters[navLinks.findIndex(l => l.hasAttribute('aria-current'))];
  let id = section?.id || '';
  if (id === 'awards' || id === 'experience') {
    id = section.querySelector('.switches [aria-pressed=true]').getAttribute('aria-controls');
  }
  a.hash = id;
}));
syncLocation();

// Accessible clipboard feedback, including a fallback for local files.
async function copyText(value, container) {
  try {
    await navigator.clipboard.writeText(value);
    return true;
  } catch {
    const area = document.createElement('textarea');
    area.value = value;
    area.className = 'visually-hidden';
    container.append(area);
    area.select();
    try { return document.execCommand('copy'); }
    catch { return false; }
    finally { area.remove(); }
  }
}
// A file:// path is private to the computer and cannot be shared as a project URL.
if (location.protocol === 'file:') {
  all('[data-copy="link"]').forEach(button => button.hidden = true);
}
all('[data-copy]').forEach(button => button.addEventListener('click', async () => {
  const caseLink = button.dataset.copy === 'link';
  const panel = button.closest('.case-body, .contact-options');
  const status = panel.querySelector('.copy-state');
  clearTimeout(status.timer);
  const value = caseLink ? location.href : button.previousElementSibling.getAttribute('href').split(':')[1];
  const copied = await copyText(value, panel);
  status.textContent = copied ? localize('Kopyalandı', 'Copied') : value;
  button.focus({preventScroll:true});
  status.timer = setTimeout(() => status.textContent = '', 2800);
}));
