const apiBase = '/api/admin';
const panels = document.querySelectorAll('.panel');
const navItems = document.querySelectorAll('.nav-item');
const toast = document.getElementById('toast');

const state = {
    productEditingId: null
};

function showToast(message) {
    toast.textContent = message;
    toast.classList.add('show');
    toast.classList.remove('hidden');
    clearTimeout(window.toastTimeout);
    window.toastTimeout = setTimeout(() => {
        toast.classList.remove('show');
        toast.classList.add('hidden');
    }, 2800);
}

function setPanel(panelId) {
    panels.forEach(panel => panel.classList.toggle('active-panel', panel.id === panelId));
    navItems.forEach(item => item.classList.toggle('active', item.dataset.panel === panelId));
}

async function fetchJson(url, options = {}) {
    try {
        const res = await fetch(url, options);
        if (!res.ok) {
            const error = await res.json().catch(() => ({}));
            throw new Error(error.message || 'Unable to reach backend');
        }
        return res.json();
    } catch (err) {
        showToast(err.message);
        throw err;
    }
}

async function loadDashboard() {
    const data = await fetchJson(`${apiBase}/dashboard`);
    document.getElementById('totalUsers').textContent = data.totalUsers || 0;
    document.getElementById('totalRevenue').textContent = `₹${Number(data.totalRevenue || 0).toLocaleString()}`;
    document.getElementById('goldSold').textContent = `${Number(data.goldSold || 0).toLocaleString()} g`;
    document.getElementById('activeSips').textContent = data.activeSips || 0;
    const body = document.getElementById('recentTransactionsBody');
    body.innerHTML = data.recentTransactions.map(tx => `
        <tr>
            <td>${tx.user_name}</td>
            <td>${tx.type}</td>
            <td>₹${Number(tx.amount).toLocaleString()}</td>
            <td><span class="badge ${tx.status === 'Completed' ? 'badge-success' : tx.status === 'Pending' ? 'badge-warning' : 'badge-danger'}">${tx.status}</span></td>
            <td>${new Date(tx.created_at).toLocaleDateString()}</td>
        </tr>
    `).join('') || '<tr><td colspan="5">No recent transactions found.</td></tr>';
}

function createStatusTag(status) {
    if (status === 'Completed') return '<span class="badge badge-success">Completed</span>';
    if (status === 'Pending') return '<span class="badge badge-warning">Pending</span>';
    return '<span class="badge badge-danger">Failed</span>';
}

async function loadUsers() {
    const data = await fetchJson(`${apiBase}/users`);
    const body = document.getElementById('usersTableBody');
    body.innerHTML = data.map(user => `
        <tr>
            <td>${user.full_name}</td>
            <td>${user.email}</td>
            <td>₹${Number(user.balance).toLocaleString()}</td>
            <td>${user.kyc_status}</td>
            <td>${user.is_active ? '<span class="badge badge-success">Active</span>' : '<span class="badge badge-danger">Inactive</span>'}</td>
            <td>
                <button class="btn btn-secondary" data-action="toggle" data-id="${user.id}" data-active="${user.is_active}">${user.is_active ? 'Deactivate' : 'Activate'}</button>
            </td>
        </tr>
    `).join('') || '<tr><td colspan="6">No users available.</td></tr>';
}

async function loadTransactions() {
    const type = document.getElementById('transactionTypeFilter').value;
    const status = document.getElementById('transactionStatusFilter').value;
    const query = new URLSearchParams({ type, status }).toString();
    const data = await fetchJson(`${apiBase}/transactions?${query}`);
    const body = document.getElementById('transactionsTableBody');
    body.innerHTML = data.map(tx => `
        <tr>
            <td>${tx.user_name}</td>
            <td>${tx.type}</td>
            <td>₹${Number(tx.amount).toLocaleString()}</td>
            <td>${createStatusTag(tx.status)}</td>
            <td>${tx.product_name || '—'}</td>
            <td>${new Date(tx.created_at).toLocaleDateString()}</td>
        </tr>
    `).join('') || '<tr><td colspan="6">No transactions found.</td></tr>';
}

async function loadProducts() {
    const data = await fetchJson(`${apiBase}/products`);
    const body = document.getElementById('productsTableBody');
    body.innerHTML = data.map(product => `
        <tr>
            <td>${product.name}</td>
            <td>${product.weight}</td>
            <td>₹${Number(product.price).toLocaleString()}</td>
            <td>${product.category}</td>
            <td>
                <button class="btn btn-secondary" data-action="edit" data-id="${product.id}">Edit</button>
                <button class="btn btn-secondary" data-action="delete" data-id="${product.id}">Delete</button>
            </td>
        </tr>
    `).join('') || '<tr><td colspan="5">No products found.</td></tr>';
}

async function loadSipPlans() {
    const data = await fetchJson(`${apiBase}/sip-plans`);
    document.getElementById('sipPlansCount').textContent = data.plans.length;
    document.getElementById('sipActiveUsers').textContent = data.totalActiveUsers;
    document.getElementById('sipCollected').textContent = `₹${Number(data.totalCollected).toLocaleString()}`;
    const body = document.getElementById('sipTableBody');
    body.innerHTML = data.plans.map(plan => `
        <tr>
            <td>${plan.plan_name}</td>
            <td>${plan.frequency}</td>
            <td>₹${Number(plan.amount).toLocaleString()}</td>
            <td>${plan.active_users_count}</td>
            <td>${plan.active ? '<span class="badge badge-success">Active</span>' : '<span class="badge badge-danger">Inactive</span>'}</td>
        </tr>
    `).join('') || '<tr><td colspan="5">No SIP plans available.</td></tr>';
}

async function loadReferrals() {
    const data = await fetchJson(`${apiBase}/referrals`);
    document.getElementById('totalReferrals').textContent = data.totalReferrals;
    document.getElementById('referralEarnings').textContent = `₹${Number(data.totalEarnings).toLocaleString()}`;
    const body = document.getElementById('referralsTableBody');
    body.innerHTML = data.items.map(item => `
        <tr>
            <td>${item.referrer_name}</td>
            <td>${item.referee_name}</td>
            <td>₹${Number(item.commission).toLocaleString()}</td>
            <td>${new Date(item.created_at).toLocaleDateString()}</td>
        </tr>
    `).join('') || '<tr><td colspan="4">No referral records found.</td></tr>';
}

async function loadSettings() {
    const data = await fetchJson(`${apiBase}/settings/gold-price`);
    document.getElementById('goldPriceInput').value = data.value;
}

async function toggleUserStatus(id, isActive) {
    await fetchJson(`${apiBase}/users/${id}/status`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ is_active: !JSON.parse(isActive) })
    });
    showToast('User status updated');
    await loadUsers();
}

async function handleProductForm(event) {
    event.preventDefault();
    const id = document.getElementById('productId').value;
    const name = document.getElementById('productName').value.trim();
    const weight = document.getElementById('productWeight').value.trim();
    const price = Number(document.getElementById('productPrice').value);
    const category = document.getElementById('productType').value;
    if (!name || !weight || !price) return showToast('Please complete all product fields');
    const payload = { name, weight, price, category };
    if (id) {
        await fetchJson(`${apiBase}/products/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        showToast('Product updated successfully');
    } else {
        await fetchJson(`${apiBase}/products`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        showToast('Product added successfully');
    }
    event.target.reset();
    document.getElementById('productId').value = '';
    await loadProducts();
}

async function handleTableAction(event) {
    const button = event.target.closest('button');
    if (!button) return;
    const action = button.dataset.action;
    const id = button.dataset.id;
    if (action === 'toggle') {
        await toggleUserStatus(id, button.dataset.active);
    }
    if (action === 'edit') {
        const product = await fetchJson(`${apiBase}/products/${id}`);
        document.getElementById('productId').value = product.id;
        document.getElementById('productName').value = product.name;
        document.getElementById('productWeight').value = product.weight;
        document.getElementById('productPrice').value = product.price;
        document.getElementById('productType').value = product.category;
        showToast('Product loaded for editing');
    }
    if (action === 'delete') {
        if (confirm('Delete this product permanently?')) {
            await fetchJson(`${apiBase}/products/${id}`, { method: 'DELETE' });
            showToast('Product deleted');
            await loadProducts();
        }
    }
}

async function updateGoldPrice(event) {
    event.preventDefault();
    const value = Number(document.getElementById('goldPriceInput').value);
    if (!value || value <= 0) return showToast('Enter a valid gold price');
    await fetchJson(`${apiBase}/settings/gold-price`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ value })
    });
    showToast('Gold price updated');
}

async function init() {
    document.getElementById('refreshButton').addEventListener('click', () => setPanel('dashboard') && loadDashboard());
    document.getElementById('reloadUsers').addEventListener('click', loadUsers);
    document.getElementById('reloadTransactions').addEventListener('click', loadTransactions);
    document.getElementById('reloadProducts').addEventListener('click', loadProducts);
    document.getElementById('reloadSip').addEventListener('click', loadSipPlans);
    document.getElementById('reloadReferrals').addEventListener('click', loadReferrals);
    document.getElementById('productForm').addEventListener('submit', handleProductForm);
    document.getElementById('goldPriceForm').addEventListener('submit', updateGoldPrice);
    document.getElementById('productsTableBody').addEventListener('click', handleTableAction);
    document.getElementById('usersTableBody').addEventListener('click', handleTableAction);

    navItems.forEach(item => {
        item.addEventListener('click', () => {
            setPanel(item.dataset.panel);
            switch (item.dataset.panel) {
                case 'dashboard': return loadDashboard();
                case 'users': return loadUsers();
                case 'transactions': return loadTransactions();
                case 'products': return loadProducts();
                case 'sip': return loadSipPlans();
                case 'referrals': return loadReferrals();
                case 'settings': return loadSettings();
            }
        });
    });

    await loadDashboard();
    await loadUsers();
    await loadTransactions();
    await loadProducts();
    await loadSipPlans();
    await loadReferrals();
    await loadSettings();
}

init().catch(err => console.error(err));
