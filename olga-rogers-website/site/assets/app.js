(() => {
  const money = n => '$' + n.toLocaleString('en-US');
  const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);

  const burger = document.querySelector('.burger');
  burger.addEventListener('click', () => {
    const open = document.querySelector('nav').classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });

  document.querySelectorAll('form.contact').forEach(form => form.addEventListener('submit', async e => {
    e.preventDefault();
    const data = new FormData(form), note = form.querySelector('.form-note');
    data.append('subject', form.dataset.subject + (form.dataset.ref ? ' ' + form.dataset.ref : ''));
    const { endpoint, email } = window.SITE;
    if (!endpoint) {
      const body = [...data].map(([k, v]) => `${k}: ${v}`).join('\n');
      location.href = `mailto:${email}?subject=${encodeURIComponent(data.get('subject'))}&body=${encodeURIComponent(body)}`;
      note.textContent = 'Your e-mail app should open — press send there to deliver the message.';
      return;
    }
    try {
      const res = await fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error(res.status);
      form.reset();
      note.textContent = 'Thank you, your message was sent.';
    } catch {
      note.textContent = 'Sorry, the message was not sent. Please call or e-mail instead.';
    }
  }));

  // The only place that reads listing data: swap this for the IDX feed.
  const all = window.LISTINGS || [];

  const card = l => `<a class="card" href="listing.html?id=${encodeURIComponent(l.id)}" style="background-image:url(${esc(l.img)})">
    <span class="badge">${esc(l.status)}</span><span class="info"><em>${esc(l.address)}, ${esc(l.city)}, FL ${esc(l.zip)}</em>
    <strong>${money(l.price)}</strong><small>${l.beds} Beds · ${l.baths} Baths · ${l.sqft.toLocaleString('en-US')} Sq Ft</small></span></a>`;

  const search = document.getElementById('search');
  if (search) {
    const PER_PAGE = 6;
    let page = 1;
    const render = () => {
      const f = Object.fromEntries(new FormData(search));
      const q = f.q.trim().toLowerCase();
      const found = all.filter(l =>
        (!q || `${l.address} ${l.city} ${l.zip} ${l.id}`.toLowerCase().includes(q)) &&
        ['status', 'city', 'zip', 'type'].every(k => !f[k] || l[k] === f[k]) &&
        (!f.min || l.price >= +f.min) && (!f.max || l.price <= +f.max) &&
        (!f.beds || l.beds >= +f.beds) && (!f.baths || l.baths >= +f.baths)
      ).sort((a, b) => f.sort === 'low' ? a.price - b.price : b.price - a.price);
      const pages = Math.ceil(found.length / PER_PAGE);
      document.getElementById('count').textContent = found.length
        ? `Showing ${(page - 1) * PER_PAGE + 1}–${Math.min(page * PER_PAGE, found.length)} of ${found.length} listings`
        : 'No listings match your search.';
      document.getElementById('results').innerHTML = found.slice((page - 1) * PER_PAGE, page * PER_PAGE).map(card).join('');
      document.getElementById('pager').innerHTML = pages > 1
        ? Array.from({ length: pages }, (_, i) => `<button data-p="${i + 1}" ${i + 1 === page ? 'aria-current="page"' : ''}>${i + 1}</button>`).join('') : '';
    };
    for (const [k, v] of new URLSearchParams(location.search)) if (search.elements[k]) search.elements[k].value = v;
    search.addEventListener('submit', e => { e.preventDefault(); page = 1; render(); });
    search.addEventListener('change', () => { page = 1; render(); });
    search.addEventListener('reset', () => setTimeout(() => { page = 1; render(); }));
    document.getElementById('pager').addEventListener('click', e => {
      if (e.target.dataset.p) { page = +e.target.dataset.p; render(); search.scrollIntoView(); }
    });
    render();
  }

  const detail = document.getElementById('detail');
  if (detail) {
    const l = all.find(x => x.id === new URLSearchParams(location.search).get('id'));
    if (!l) {
      detail.innerHTML = '<p>Property not found. <a href="listings.html"><u>Back to listings</u></a></p>';
    } else {
      detail.innerHTML = `<img src="${esc(l.img)}" alt="Illustration of ${esc(l.address)}"><p class="price">${money(l.price)}</p>
        <h1>${esc(l.address)}</h1><p>${esc(l.city)}, FL ${esc(l.zip)} · ${esc(l.status)}</p>
        <p>${l.beds} Beds · ${l.baths} Baths · ${l.sqft.toLocaleString('en-US')} Sq Ft · ${esc(l.type)} · MLS # ${esc(l.id)}</p>`;
      document.querySelector('form.contact').dataset.ref = l.id;
    }
  }
})();
