// GOLDe5 Admin Panel - JavaScript

const API_BASE = 'http://localhost:5000/api/admin';
let currentPage = 'dashboard';
let editingProductId = null;
let editingUserId = null;

// ===== UTILITY FUNCTIONS =====
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast active ${type}`;
    setTimeout(() => toast.classList.remove('active'), 3000);
}

function showSpinner(show = true) {
    document.getElementById('loadingSpinner').classList.toggle('active', show);
}

async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        showSpinner(true);
        const options = {
            method,
            headers: { 'Content-Type': 'application/json' }
        };
        if (data) options.body = JSON.stringify(data);
        
        const response = await fetch(`${API_BASE}${endpoint}`, options);
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.statusText}`);
        }
        
        const result = await response.json();
        showSpinner(false);
        return result;
    } catch (error) {
        showSpinner(false);
        showToast(`Error: ${error.message}`, 'error');
        console.error(error);
        throw error;
    }
}

// ===== NAVIGATION =====
document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', (e) => {
        e.preventDefault();
        const page = item.dataset.page;
        switchPage(page);
        
        // Close mobile menu
        document.querySelector('.sidebar').classList.remove('open');
    });
});

document.getElementById('menuToggle').addEventListener('click', () => {
    document.querySelector('.sidebar').classList.toggle('open');
});

function switchPage(page) {
    // Hide all pages
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-item').forEach(item => item.classList.remove('active'));
    
    // Show selected page
    document.getElementById(`${page}-page`)?.classList.add('active');
    document.querySelector(`[data-page="${page}"]`)?.classList.add('active');
    
    // Update title
    const titles = {
        dashboard: 'Dashboard',
        users: 'User Management',
        transactions: 'Transactions',
        products: 'Products',
        sip: 'SIP Plans',
        referrals: 'Referrals',
        settings: 'Settings'
    };
    document.getElementById('pageTitle').textContent = titles[page];
    
    currentPage = page;
    loadPageData(page);
}

// ===== LOAD PAGE DATA =====
async function loadPageData(page) {
    try {
        switch(page) {
            case 'dashboard':
                await loadDashboard();
                break;
            case 'users':
                await loadUsers();
                break;
            case 'transactions':
                await loadTransactions();
                break;
            case 'products':
                await loadProducts();
                break;
            case 'sip':
                await loadSips();
                break;
            case 'referrals':
                await loadReferrals();
                break;
            case 'settings':
                await loadSettings();
                break;
        }
    } catch (error) {
        console.error('Error loading page:', error);
    }
}

// ===== DASHBOARD =====
async function loadDashboard() {
    try {
        const data = await apiCall('/dashboard');
        
        document.getElementById('totalUsers').textContent = data.totalUsers;
        document.getElementById('totalRevenue').textContent = `₹${Number(data.totalRevenue).toLocaleString('en-IN', {maximumFractionDigits: 0})}`;
        document.getElementById('goldSold').textContent = `${Number(data.goldSold).toFixed(2)}g`;
        document.getElementById('activeSips').textContent = data.activeSips;
        
        const tbody = document.getElementById('recentTransactionsBody');
        tbody.innerHTML = '';
        
        if (data.recentTransactions.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center">No transactions yet</td></tr>';
            return;
        }
        
        data.recentTransactions.forEach(txn => {
            const row = document.createElement('tr');
            const date = new Date(txn.created_at).toLocaleDateString();
            const statusBadge = `<span class="badge badge-${txn.status.toLowerCase()}">${txn.status}</span>`;
            
            row.innerHTML = `
                <td>${txn.user_name}</td>
                <td>${txn.type}</td>
                <td>₹${Number(txn.amount).toLocaleString('en-IN', {maximumFractionDigits: 2})}</td>
                <td>${statusBadge}</td>
                <td>${date}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

// ===== USERS MANAGEMENT =====
async function loadUsers() {
    try {
        const users = await apiCall('/users');
        renderUsersTable(users);
    } catch (error) {
        console.error('Error loading users:', error);
    }
}

function renderUsersTable(users) {
    const tbody = document.getElementById('usersTableBody');
    tbody.innerHTML = '';
    
    if (users.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center">No users found</td></tr>';
        return;
    }
    
    users.forEach(user => {
        const row = document.createElement('tr');
        const kycBadge = `<span class="badge badge-${user.kyc_status}">${user.kyc_status}</span>`;
        const statusBadge = `<span class="badge badge-${user.is_active ? 'active' : 'inactive'}">${user.is_active ? 'Active' : 'Inactive'}</span>`;
        
        row.innerHTML = `
            <td>${user.full_name}</td>
            <td>${user.email}</td>
            <td>₹${Number(user.balance).toLocaleString('en-IN', {maximumFractionDigits: 2})}</td>
            <td>${kycBadge}</td>
            <td>${statusBadge}</td>
            <td>
                <button class="btn-secondary btn-small" onclick="editUser(${user.id})">Edit</button>
                <button class="btn-danger btn-small" onclick="toggleUserStatus(${user.id}, ${user.is_active})">
                    ${user.is_active ? 'Deactivate' : 'Activate'}
                </button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

async function toggleUserStatus(userId, currentStatus) {
    try {
        const newStatus = !currentStatus;
        await apiCall(`/users/${userId}/status`, 'PATCH', { is_active: newStatus });
        showToast(`User ${newStatus ? 'activated' : 'deactivated'} successfully`);
        await loadUsers();
    } catch (error) {
        console.error('Error toggling user status:', error);
    }
}

function editUser(userId) {
    // Placeholder for edit functionality
    showToast('User edit feature coming soon', 'info');
}

// Setup user filters
document.getElementById('usersSearchInput')?.addEventListener('input', filterUsersTable);
document.getElementById('kycStatusFilter')?.addEventListener('change', filterUsersTable);
document.getElementById('activeStatusFilter')?.addEventListener('change', filterUsersTable);

function filterUsersTable() {
    // This is a client-side filter (could be enhanced with server-side filtering)
    const searchTerm = document.getElementById('usersSearchInput')?.value.toLowerCase() || '';
    const kycStatus = document.getElementById('kycStatusFilter')?.value || '';
    const activeStatus = document.getElementById('activeStatusFilter')?.value;
    
    document.querySelectorAll('#usersTableBody tr').forEach(row => {
        const name = row.cells[0]?.textContent.toLowerCase() || '';
        const email = row.cells[1]?.textContent.toLowerCase() || '';
        const kyc = row.cells[3]?.textContent.toLowerCase() || '';
        const status = row.cells[4]?.textContent.toLowerCase() || '';
        
        const matchesSearch = name.includes(searchTerm) || email.includes(searchTerm);
        const matchesKyc = !kycStatus || kyc.includes(kycStatus);
        const matchesStatus = activeStatus === '' || status.includes(activeStatus ? 'active' : 'inactive');
        
        row.style.display = (matchesSearch && matchesKyc && matchesStatus) ? '' : 'none';
    });
}

// ===== TRANSACTIONS =====
async function loadTransactions() {
    try {
        const transactions = await apiCall('/transactions');
        renderTransactionsTable(transactions);
    } catch (error) {
        console.error('Error loading transactions:', error);
    }
}

function renderTransactionsTable(transactions) {
    const tbody = document.getElementById('transactionsTableBody');
    tbody.innerHTML = '';
    
    if (transactions.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No transactions found</td></tr>';
        return;
    }
    
    transactions.forEach(txn => {
        const row = document.createElement('tr');
        const date = new Date(txn.created_at).toLocaleDateString();
        const statusBadge = `<span class="badge badge-${txn.status.toLowerCase()}">${txn.status}</span>`;
        
        row.innerHTML = `
            <td>${txn.user_name}</td>
            <td>${txn.product_name || '—'}</td>
            <td>${txn.type}</td>
            <td>₹${Number(txn.amount).toLocaleString('en-IN', {maximumFractionDigits: 2})}</td>
            <td>${statusBadge}</td>
            <td>${date}</td>
            <td>
                <button class="btn-secondary btn-small" onclick="viewTransactionDetails(${txn.id})">View</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function viewTransactionDetails(txnId) {
    showToast('Transaction details feature coming soon', 'info');
}

// Setup transaction filters
document.getElementById('typeFilter')?.addEventListener('change', filterTransactionsTable);
document.getElementById('statusFilter')?.addEventListener('change', filterTransactionsTable);
document.getElementById('transactionsSearchInput')?.addEventListener('input', filterTransactionsTable);

function filterTransactionsTable() {
    const typeFilter = document.getElementById('typeFilter')?.value || '';
    const statusFilter = document.getElementById('statusFilter')?.value || '';
    const searchTerm = document.getElementById('transactionsSearchInput')?.value.toLowerCase() || '';
    
    document.querySelectorAll('#transactionsTableBody tr').forEach(row => {
        const type = row.cells[2]?.textContent.toLowerCase() || '';
        const status = row.cells[4]?.textContent.toLowerCase() || '';
        const user = row.cells[0]?.textContent.toLowerCase() || '';
        const amount = row.cells[3]?.textContent.toLowerCase() || '';
        
        const matchesType = !typeFilter || type.includes(typeFilter.toLowerCase());
        const matchesStatus = !statusFilter || status.includes(statusFilter.toLowerCase());
        const matchesSearch = user.includes(searchTerm) || amount.includes(searchTerm);
        
        row.style.display = (matchesType && matchesStatus && matchesSearch) ? '' : 'none';
    });
}

// ===== PRODUCTS MANAGEMENT =====
async function loadProducts() {
    try {
        const products = await apiCall('/products');
        renderProductsGrid(products);
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

function renderProductsGrid(products) {
    const grid = document.getElementById('productsGrid');
    grid.innerHTML = '';
    
    if (products.length === 0) {
        grid.innerHTML = '<div class="text-center" style="grid-column: 1/-1;">No products found</div>';
        return;
    }
    
    products.forEach(product => {
        const card = document.createElement('div');
        card.className = 'product-card';
        const icon = product.category === 'Coin' ? '🪙' : '⭐';
        
        card.innerHTML = `
            <div class="product-icon">${icon}</div>
            <div class="product-name">${product.name}</div>
            <div class="product-details">
                <div>Weight: ${product.weight}</div>
                <div>Price: ₹${Number(product.price).toLocaleString('en-IN', {maximumFractionDigits: 2})}</div>
            </div>
            <div class="product-actions">
                <button class="btn-secondary btn-small" onclick="editProduct(${product.id})">Edit</button>
                <button class="btn-danger btn-small" onclick="deleteProduct(${product.id})">Delete</button>
            </div>
        `;
        grid.appendChild(card);
    });
}

async function deleteProduct(productId) {
    if (!confirm('Are you sure you want to delete this product?')) return;
    
    try {
        await apiCall(`/products/${productId}`, 'DELETE');
        showToast('Product deleted successfully');
        await loadProducts();
    } catch (error) {
        console.error('Error deleting product:', error);
    }
}

function editProduct(productId) {
    editingProductId = productId;
    // Load product data and populate form (simplified for now)
    document.getElementById('productModal').classList.add('active');
}

document.getElementById('addProductBtn')?.addEventListener('click', () => {
    editingProductId = null;
    document.getElementById('productForm').reset();
    document.getElementById('productModal').classList.add('active');
});

document.getElementById('closeProductModal')?.addEventListener('click', () => {
    document.getElementById('productModal').classList.remove('active');
});

document.getElementById('cancelProductBtn')?.addEventListener('click', () => {
    document.getElementById('productModal').classList.remove('active');
});

document.getElementById('productForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById('productName').value,
        weight: document.getElementById('productWeight').value,
        price: parseFloat(document.getElementById('productPrice').value),
        category: document.getElementById('productCategory').value
    };
    
    try {
        if (editingProductId) {
            await apiCall(`/products/${editingProductId}`, 'PUT', data);
            showToast('Product updated successfully');
        } else {
            await apiCall('/products', 'POST', data);
            showToast('Product created successfully');
        }
        
        document.getElementById('productModal').classList.remove('active');
        await loadProducts();
    } catch (error) {
        console.error('Error saving product:', error);
    }
});

// ===== SIP PLANS =====
async function loadSips() {
    try {
        const data = await apiCall('/sip-plans');
        
        document.getElementById('sipActiveUsers').textContent = data.totalActiveUsers;
        document.getElementById('sipTotalCollected').textContent = `₹${Number(data.totalCollected).toLocaleString('en-IN', {maximumFractionDigits: 0})}`;
        
        const tbody = document.getElementById('sipTableBody');
        tbody.innerHTML = '';
        
        if (data.plans.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No SIP plans found</td></tr>';
            return;
        }
        
        data.plans.forEach(plan => {
            const row = document.createElement('tr');
            const statusBadge = `<span class="badge badge-${plan.active ? 'active' : 'inactive'}">${plan.active ? 'Active' : 'Inactive'}</span>`;
            
            row.innerHTML = `
                <td>${plan.plan_name}</td>
                <td>${plan.frequency}</td>
                <td>₹${Number(plan.amount).toLocaleString('en-IN', {maximumFractionDigits: 2})}</td>
                <td>${plan.active_users_count}</td>
                <td>${statusBadge}</td>
                <td>
                    <button class="btn-secondary btn-small" onclick="editSip(${plan.id})">Edit</button>
                    <button class="btn-danger btn-small" onclick="deleteSip(${plan.id})">Delete</button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading SIPs:', error);
    }
}

async function deleteSip(sipId) {
    if (!confirm('Are you sure?')) return;
    showToast('SIP deletion coming soon', 'info');
}

function editSip(sipId) {
    showToast('SIP edit feature coming soon', 'info');
}

document.getElementById('addSipBtn')?.addEventListener('click', () => {
    document.getElementById('sipForm').reset();
    document.getElementById('sipModal').classList.add('active');
});

document.getElementById('closeSipModal')?.addEventListener('click', () => {
    document.getElementById('sipModal').classList.remove('active');
});

document.getElementById('cancelSipBtn')?.addEventListener('click', () => {
    document.getElementById('sipModal').classList.remove('active');
});

document.getElementById('sipForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        plan_name: document.getElementById('sipPlanName').value,
        frequency: document.getElementById('sipFrequency').value,
        amount: parseFloat(document.getElementById('sipAmount').value)
    };
    
    try {
        await apiCall('/sip-plans', 'POST', data);
        showToast('SIP plan created successfully');
        document.getElementById('sipModal').classList.remove('active');
        await loadSips();
    } catch (error) {
        console.error('Error creating SIP:', error);
    }
});

// ===== REFERRALS =====
async function loadReferrals() {
    try {
        const data = await apiCall('/referrals');
        
        document.getElementById('totalReferrals').textContent = data.totalReferrals;
        document.getElementById('totalCommission').textContent = `₹${Number(data.totalEarnings).toLocaleString('en-IN', {maximumFractionDigits: 0})}`;
        
        const tbody = document.getElementById('referralsTableBody');
        tbody.innerHTML = '';
        
        if (data.items.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center">No referrals found</td></tr>';
            return;
        }
        
        data.items.forEach(item => {
            const row = document.createElement('tr');
            const date = new Date(item.created_at).toLocaleDateString();
            
            row.innerHTML = `
                <td>${item.referrer_name}</td>
                <td>${item.referee_name}</td>
                <td>₹${Number(item.commission).toLocaleString('en-IN', {maximumFractionDigits: 2})}</td>
                <td>${date}</td>
                <td>
                    <button class="btn-secondary btn-small" onclick="viewReferralDetails(${item.id})">Details</button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading referrals:', error);
    }
}

function viewReferralDetails(referralId) {
    showToast('Referral details feature coming soon', 'info');
}

// ===== SETTINGS =====
async function loadSettings() {
    try {
        const priceData = await apiCall('/settings/gold-price');
        document.getElementById('goldPriceInput').value = priceData.value;
    } catch (error) {
        console.error('Error loading settings:', error);
    }
}

document.getElementById('updatePriceBtn')?.addEventListener('click', async () => {
    try {
        const value = parseFloat(document.getElementById('goldPriceInput').value);
        if (!value || value <= 0) {
            showToast('Please enter a valid price', 'error');
            return;
        }
        
        await apiCall('/settings/gold-price', 'PUT', { value });
        showToast('Gold price updated successfully');
    } catch (error) {
        console.error('Error updating gold price:', error);
    }
});

// ===== ADDITIONAL EVENT HANDLERS =====
document.getElementById('notificationBtn')?.addEventListener('click', () => {
    showToast('No new notifications', 'info');
});

document.getElementById('logoutBtn')?.addEventListener('click', () => {
    if (confirm('Are you sure you want to logout?')) {
        showToast('Logged out successfully');
        setTimeout(() => window.location.href = '/', 1000);
    }
});

document.querySelector('.link-view-all')?.addEventListener('click', (e) => {
    e.preventDefault();
    switchPage('transactions');
});

// ===== INITIAL LOAD =====
document.addEventListener('DOMContentLoaded', () => {
    switchPage('dashboard');
});
