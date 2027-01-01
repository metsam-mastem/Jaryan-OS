'use strict';
const api = '/api/v1';
let selectedOutcome = null;

async function getJson(path) {
  const response = await fetch(api + path);
  const data = await response.json();
  if (!response.ok) throw new Error((data.error && data.error.message) || 'درخواست ناموفق بود.');
  return data;
}

function renderCatalog(items) {
  const catalog = document.querySelector('#catalog');
  catalog.replaceChildren();
  for (const outcome of items) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'outcome';
    button.dataset.outcomeId = outcome.id;
    button.setAttribute('aria-pressed', String(selectedOutcome === outcome.id));
    const tag = document.createElement('span');
    tag.className = 'tag';
    const categoryLabels = {
      digital_product: 'محصول دیجیتال',
      research: 'پژوهش',
      content: 'محتوا',
      data: 'داده',
      software: 'نرم‌افزار',
      general: 'سایر درخواست‌ها'
    };
    tag.textContent = categoryLabels[outcome.category] || 'خدمت';
    const title = document.createElement('strong');
    title.textContent = outcome.title;
    const description = document.createElement('small');
    description.textContent = outcome.description;
    button.append(tag, title, description);
    button.addEventListener('click', () => {
      selectedOutcome = outcome.id;
      for (const card of catalog.querySelectorAll('.outcome')) {
        card.setAttribute('aria-pressed', String(card.dataset.outcomeId === selectedOutcome));
      }
      document.querySelector('#intent').focus();
      document.querySelector('#intent-status').textContent = 'انتخاب شد: ' + outcome.title;
    });
    catalog.append(button);
  }
  if (!items.length) catalog.textContent = 'فعلاً گزینه‌ای در کاتالوگ وجود ندارد.';
}

function renderRequests(items) {
  const target = document.querySelector('#requests');
  target.replaceChildren();
  if (!items.length) {
    const empty = document.createElement('p');
    empty.className = 'muted';
    empty.textContent = 'هنوز درخواستی ثبت نشده است.';
    target.append(empty);
    return;
  }
  for (const request of items) {
    const row = document.createElement('article');
    row.className = 'request';
    const intent = document.createElement('p');
    intent.textContent = request.intent;
    const meta = document.createElement('small');
    const time = request.created_at ? new Date(request.created_at).toLocaleString() : '';
    meta.textContent = 'وضعیت: ثبت‌شده · اجرا: شروع نشده · ' + time;
    row.append(intent, meta);
    target.append(row);
  }
}

async function refresh() {
  const [health, catalog, requestData, workspaceData] = await Promise.all([
    getJson('/health'),
    getJson('/outcomes'),
    getJson('/requests'),
    getJson('/workspaces')
  ]);
  document.querySelector('#runtime').textContent = health.status;
  document.querySelector('#runtime-detail').textContent = health.product + ' · API ' + health.api_version;
  renderCatalog(catalog.items);
  renderRequests(requestData.items);
  const list = document.querySelector('#items');
  list.replaceChildren();
  if (!workspaceData.items.length) {
    const empty = document.createElement('li');
    empty.className = 'muted';
    empty.textContent = 'هنوز Workspace ساخته نشده است.';
    list.append(empty);
  }
  for (const workspace of workspaceData.items) {
    const item = document.createElement('li');
    item.textContent = workspace.name + ' (' + workspace.slug + ')';
    list.append(item);
  }
}

document.querySelector('#intent-form').addEventListener('submit', async (event) => {
  event.preventDefault();
  const status = document.querySelector('#intent-status');
  const field = document.querySelector('#intent');
  const selectedCard = selectedOutcome ? Array.from(document.querySelectorAll('.outcome')).find(card => card.dataset.outcomeId === selectedOutcome) : null;
  const selected = selectedCard ? selectedCard.querySelector('strong') : null;
  const intent = field.value.trim() || (selected ? 'درخواست: ' + selected.textContent : '');
  if (!intent) {
    status.textContent = 'یک گزینه انتخاب کنید یا خواسته خود را بنویسید.';
    field.focus();
    return;
  }
  status.textContent = 'در حال ثبت درخواست…';
  try {
    const response = await fetch(api + '/requests', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({intent, outcome_id: selectedOutcome})
    });
    const result = await response.json();
    if (!response.ok) throw new Error((result.error && result.error.message) || 'ثبت درخواست ناموفق بود.');
    field.value = '';
    selectedOutcome = null;
    status.textContent = 'درخواست ثبت شد. هنوز اجرا نشده است.';
    await refresh();
  } catch (error) {
    status.textContent = error.message;
  }
});

document.querySelector('#clear-selection').addEventListener('click', () => {
  selectedOutcome = null;
  for (const card of document.querySelectorAll('.outcome')) card.setAttribute('aria-pressed', 'false');
  document.querySelector('#intent-status').textContent = 'انتخاب کاتالوگ پاک شد.';
});

document.querySelector('#create').addEventListener('submit', async (event) => {
  event.preventDefault();
  const status = document.querySelector('#workspace-status');
  status.textContent = 'در حال ایجاد…';
  try {
    const response = await fetch(api + '/workspaces', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({name: document.querySelector('#name').value})
    });
    const result = await response.json();
    if (!response.ok) throw new Error((result.error && result.error.message) || 'ایجاد Workspace ناموفق بود.');
    document.querySelector('#name').value = '';
    status.textContent = 'فضای کاری ایجاد شد: ' + result.slug;
    await refresh();
  } catch (error) {
    status.textContent = error.message;
  }
});

refresh().catch((error) => {
  document.querySelector('#runtime').textContent = 'سرویس در دسترس نیست';
  document.querySelector('#runtime-detail').textContent = error.message;
  document.querySelector('#catalog').textContent = 'دریافت کاتالوگ ممکن نشد.';
  document.querySelector('#requests').textContent = 'دریافت درخواست‌ها ممکن نشد.';
});
