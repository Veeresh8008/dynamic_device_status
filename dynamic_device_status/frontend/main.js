const API = '/api';
const companySelect = document.getElementById('companySelect');
const devicesContainer = document.getElementById('devices');
const filterSelect = document.getElementById('filterSelect');
const banner = document.getElementById('banner');
let lastStatuses = {};
let refreshInterval = 10000;
async function fetchCompanies(){const res = await fetch(`${API}/companies`);const companies = await res.json();companySelect.innerHTML = '';companies.forEach(c => {const opt = document.createElement('option');opt.value = c.id;opt.textContent = c.name;companySelect.appendChild(opt);});}
function renderDevices(devices){devicesContainer.innerHTML = '';const filter = filterSelect.value;devices.forEach(d => {if(filter !== 'all' && d.status !== filter) return;const card = document.createElement('div');card.className = 'device-card';card.innerHTML = `<div><strong>${d.name}</strong></div><div>Last seen: ${d.last_seen ? new Date(d.last_seen).toLocaleString() : 'Never'}</div><div class='status ${d.status}'>${d.status.toUpperCase()}</div>`;devicesContainer.appendChild(card);});}
function showBanner(msg){banner.textContent = msg;banner.classList.remove('hidden');setTimeout(()=> banner.classList.add('hidden'), 4000);}
async function fetchAndRender(){const companyId = companySelect.value;if(!companyId) return;const res = await fetch(`${API}/companies/${companyId}/devices`);const devices = await res.json();devices.forEach(d => {const prev = lastStatuses[d.id];if(prev === 'offline' && d.status === 'online') showBanner(`${d.name} is now ONLINE`);lastStatuses[d.id] = d.status;});renderDevices(devices);}
companySelect.addEventListener('change', ()=>{ lastStatuses = {}; fetchAndRender(); });
filterSelect.addEventListener('change', fetchAndRender);
(async function init(){await fetchCompanies();if(companySelect.options.length) companySelect.selectedIndex = 0;await fetchAndRender();setInterval(fetchAndRender, refreshInterval);})();