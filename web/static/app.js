async function postJSON(url, data) {
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data || {})
  });
  return res.json();
}

document.getElementById('start').onclick = async () => {
  const out = await postJSON('/api/start', {});
  document.getElementById('out').textContent = JSON.stringify(out, null, 2);
};
document.getElementById('stop').onclick = async () => {
  const out = await postJSON('/api/stop', {});
  document.getElementById('out').textContent = JSON.stringify(out, null, 2);
};
document.getElementById('status').onclick = async () => {
  const res = await fetch('/api/status');
  const out = await res.json();
  document.getElementById('out').textContent = JSON.stringify(out, null, 2);
};
document.getElementById('download').onclick = async () => {
  const itemid = document.getElementById('modid').value;
  const appid = document.getElementById('appid').value;
  const res = await postJSON('/api/mods/download', { itemid, appid });
  document.getElementById('out').textContent = JSON.stringify(res, null, 2);
};
