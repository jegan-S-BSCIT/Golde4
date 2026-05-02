// GOLDe5 - Frontend JavaScript
// Handles authentication, API calls, and UI interactions

const API_BASE = 'http://localhost:5000/api';

// DOM Elements
const authModal = document.getElementById('authModal');
const authContent = document.getElementById('authContent');

// Session Management
let currentUser = null;
let userToken = localStorage.getItem('golde5_token');

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    checkAuthStatus();
    setupEventListeners();
});

// Check if user is logged in
function checkAuthStatus() {
    if (userToken) {
        // Verify token and get user data
        fetch(`${API_BASE}/dashboard/${getUserIdFromToken()}`, {
            headers: {
                'Authorization': `Bearer ${userToken}`
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.portfolio) {
                currentUser = { id: getUserIdFromToken(), token: userToken };
                updateUIForLoggedInUser();
            } else {
                logout();
            }
        })
        .catch(() => {
            logout();
        });
    }
}

// Setup event listeners
function setupEventListeners() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
}

// Modal functions
function showLogin() {
    showAuthModal('login');
}

function showRegister() {
    showAuthModal('register');
}

function showAuthModal(type) {
    let html = '';

    if (type === 'login') {
        html = `
            <h2 class="text-2xl font-bold mb-6 text-center">Login to GOLDe5</h2>
            <form id="loginForm" class="space-y-4">
                <div class="form-group">
                    <label for="loginEmail">Email</label>
                    <input type="email" id="loginEmail" required>
                </div>
                <div class="form-group">
                    <label for="loginPassword">Password</label>
                    <input type="password" id="loginPassword" required>
                </div>
                <button type="submit" class="btn-primary w-full">Login</button>
                <div id="loginMessage"></div>
            </form>
            <p class="text-center mt-4">
                Don't have an account?
                <a href="#" onclick="showRegister()" class="gold-text font-semibold">Register here</a>
            </p>
        `;
    } else {
        html = `
            <h2 class="text-2xl font-bold mb-6 text-center">Create GOLDe5 Account</h2>
            <form id="registerForm" class="space-y-4">
                <div class="form-group">
                    <label for="registerName">Full Name</label>
                    <input type="text" id="registerName" required>
                </div>
                <div class="form-group">
                    <label for="registerEmail">Email</label>
                    <input type="email" id="registerEmail" required>
                </div>
                <div class="form-group">
                    <label for="registerPassword">Password (min 6 characters)</label>
                    <input type="password" id="registerPassword" required minlength="6">
                </div>
                <button type="submit" class="btn-primary w-full">Create Account</button>
                <div id="registerMessage"></div>
            </form>
            <p class="text-center mt-4">
                Already have an account?
                <a href="#" onclick="showLogin()" class="gold-text font-semibold">Login here</a>
            </p>
        `;
    }

    authContent.innerHTML = html;
    authModal.style.display = 'block';

    // Add form event listeners
    if (type === 'login') {
        document.getElementById('loginForm').addEventListener('submit', handleLogin);
    } else {
        document.getElementById('registerForm').addEventListener('submit', handleRegister);
    }
}

function closeModal() {
    authModal.style.display = 'none';
}

// Authentication handlers
async function handleRegister(e) {
    e.preventDefault();

    const name = document.getElementById('registerName').value;
    const email = document.getElementById('registerEmail').value;
    const password = document.getElementById('registerPassword').value;
    const messageDiv = document.getElementById('registerMessage');

    try {
        const response = await fetch(`${API_BASE}/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, password })
        });

        const data = await response.json();

        if (response.ok) {
            messageDiv.innerHTML = '<div class="success-message">Account created successfully! Please login.</div>';
            setTimeout(() => {
                showLogin();
            }, 2000);
        } else {
            messageDiv.innerHTML = `<div class="error-message">${data.message}</div>`;
        }
    } catch (error) {
        messageDiv.innerHTML = '<div class="error-message">Network error. Please try again.</div>';
    }
}

async function handleLogin(e) {
    e.preventDefault();

    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    const messageDiv = document.getElementById('loginMessage');

    try {
        const response = await fetch(`${API_BASE}/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            userToken = data.token;
            currentUser = data.user;
            localStorage.setItem('golde5_token', userToken);
            closeModal();
            updateUIForLoggedInUser();
            // Redirect to dashboard
            window.location.href = 'dashboard.html';
        } else {
            messageDiv.innerHTML = `<div class="error-message">${data.message}</div>`;
        }
    } catch (error) {
        messageDiv.innerHTML = '<div class="error-message">Network error. Please try again.</div>';
    }
}

function logout() {
    localStorage.removeItem('golde5_token');
    userToken = null;
    currentUser = null;
    updateUIForLoggedOutUser();
    window.location.href = 'index.html';
}

function updateUIForLoggedInUser() {
    // Update navbar buttons
    const navButtons = document.querySelector('.nav-buttons');
    if (navButtons) {
        navButtons.innerHTML = `
            <span class="text-sm mr-4">Welcome, ${currentUser.name}</span>
            <button class="btn-secondary" onclick="window.location.href='dashboard.html'">Dashboard</button>
            <button class="btn-secondary" onclick="logout()">Logout</button>
        `;
    }
}

function updateUIForLoggedOutUser() {
    const navButtons = document.querySelector('.nav-buttons');
    if (navButtons) {
        navButtons.innerHTML = `
            <button class="btn-secondary" onclick="showLogin()">Login</button>
            <button class="btn-primary" onclick="showRegister()">Start Investing</button>
        `;
    }
}

// Utility functions
function getUserIdFromToken() {
    if (!userToken) return null;
    try {
        const payload = JSON.parse(atob(userToken.split('.')[1]));
        return payload.id;
    } catch {
        return null;
    }
}

function scrollToFeatures() {
    document.getElementById('features').scrollIntoView({ behavior: 'smooth' });
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target == authModal) {
        closeModal();
    }
}