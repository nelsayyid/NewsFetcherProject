// static/main.js
// Updated to format scraped data better

document.getElementById('sync').addEventListener('click', async () => {
  const res = await fetch('/sync', { method: 'POST' });
  const data = await res.json();
  alert(`Fetched ${data.synced} WNBA articles`);
});

document.getElementById('load').addEventListener('click', async () => {
  const uid = document.getElementById('userId').value;
  const limit = document.getElementById('limit').value || 10;

  let url = `/posts?limit=${limit}`;
  if (uid) url += `&userId=${uid}`;

  const res = await fetch(url);
  const posts = await res.json();

  const list = document.getElementById('posts');
  list.innerHTML = '';

  posts.forEach(p => {
    const li = document.createElement('li');

    // Split body into description and link since we combined them during scraping
    let [summary, link] = p.body.split('\n');

    li.innerHTML = `
      <strong>${p.title}</strong><br>
      ${summary || ''}<br>
      <a href="${link}" target="_blank">${link}</a>
    `;
    list.appendChild(li);
  });
});
