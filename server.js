require('dotenv').config();
const path = require('path');
const express = require('express');
const cors = require('cors');
const mysql = require('mysql2/promise');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');

const app = express();
const PORT = process.env.PORT || 5000;
const JWT_SECRET = process.env.JWT_SECRET || 'golde5_super_secret_key_change_in_prod';

const MYSQL_HOST = process.env.MYSQL_HOST || '127.0.0.1';
const MYSQL_USER = process.env.MYSQL_USER || 'root';
const MYSQL_PASSWORD = process.env.MYSQL_PASSWORD || '';
const MYSQL_DATABASE = process.env.MYSQL_DATABASE || 'golde5_admin';

const pool = mysql.createPool({
    host: MYSQL_HOST,
    user: MYSQL_USER,
    password: MYSQL_PASSWORD,
    database: MYSQL_DATABASE,
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0,
    decimalNumbers: true
});

async function dbQuery(sql, params = []) {
    const [rows] = await pool.execute(sql, params);
    return rows;
}

// Middleware
app.use(express.json());
app.use(cors());
app.use('/admin', express.static(path.join(__dirname, 'admin')));
app.use('/admin/assets', express.static(path.join(__dirname, 'assets')));

// Serve frontend static files
app.use(express.static(__dirname));

// Health check
app.get('/api/health', (req, res) => {
    res.json({ status: 'ok' });
});

// Admin dashboard summary
app.get('/api/admin/dashboard', async (req, res) => {
    try {
        const totalUsers = await dbQuery('SELECT COUNT(*) AS count FROM users');
        const revenue = await dbQuery("SELECT COALESCE(SUM(amount), 0) AS total FROM transactions WHERE status = 'Completed'");
        const goldSold = await dbQuery("SELECT COALESCE(SUM(weight), 0) AS total FROM transactions WHERE type = 'Buy' AND status = 'Completed'");
        const activeSips = await dbQuery('SELECT COUNT(*) AS count FROM sip_plans WHERE active = 1');
        const recentTransactions = await dbQuery(
            `SELECT t.id, u.full_name AS user_name, t.type, t.amount, t.status, p.name AS product_name, t.created_at
              FROM transactions t
              JOIN users u ON u.id = t.user_id
              LEFT JOIN products p ON p.id = t.product_id
              ORDER BY t.created_at DESC
              LIMIT 8`
        );

        res.json({
            totalUsers: totalUsers[0]?.count || 0,
            totalRevenue: revenue[0]?.total || 0,
            goldSold: goldSold[0]?.total || 0,
            activeSips: activeSips[0]?.count || 0,
            recentTransactions
        });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve dashboard data' });
    }
});

// USER MANAGEMENT
app.get('/api/admin/users', async (req, res) => {
    try {
        const users = await dbQuery('SELECT id, full_name, email, balance, kyc_status, is_active FROM users ORDER BY created_at DESC LIMIT 120');
        res.json(users);
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve users' });
    }
});

app.patch('/api/admin/users/:id/status', async (req, res) => {
    try {
        const { id } = req.params;
        const { is_active } = req.body;
        await dbQuery('UPDATE users SET is_active = ? WHERE id = ?', [is_active ? 1 : 0, id]);
        res.json({ message: 'User status updated' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to update user status' });
    }
});

// TRANSACTIONS
app.get('/api/admin/transactions', async (req, res) => {
    try {
        const queryParts = ['SELECT t.id, u.full_name AS user_name, p.name AS product_name, t.type, t.amount, t.status, t.created_at FROM transactions t JOIN users u ON u.id = t.user_id LEFT JOIN products p ON p.id = t.product_id'];
        const params = [];
        if (req.query.type) {
            queryParts.push('WHERE t.type = ?');
            params.push(req.query.type);
        }
        if (req.query.status) {
            queryParts.push(req.query.type ? 'AND t.status = ?' : 'WHERE t.status = ?');
            params.push(req.query.status);
        }
        queryParts.push('ORDER BY t.created_at DESC LIMIT 120');
        const transactions = await dbQuery(queryParts.join(' '), params);
        res.json(transactions);
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve transactions' });
    }
});

// PRODUCTS
app.get('/api/admin/products', async (req, res) => {
    try {
        const products = await dbQuery('SELECT id, name, weight, price, category FROM products ORDER BY created_at DESC');
        res.json(products);
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve products' });
    }
});

app.get('/api/admin/products/:id', async (req, res) => {
    try {
        const [product] = await dbQuery('SELECT id, name, weight, price, category FROM products WHERE id = ?', [req.params.id]);
        if (!product) return res.status(404).json({ message: 'Product not found' });
        res.json(product);
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve product' });
    }
});

app.post('/api/admin/products', async (req, res) => {
    try {
        const { name, weight, price, category } = req.body;
        await dbQuery('INSERT INTO products (name, weight, price, category) VALUES (?, ?, ?, ?)', [name, weight, price, category]);
        res.status(201).json({ message: 'Product created' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to create product' });
    }
});

app.put('/api/admin/products/:id', async (req, res) => {
    try {
        const { name, weight, price, category } = req.body;
        await dbQuery('UPDATE products SET name = ?, weight = ?, price = ?, category = ? WHERE id = ?', [name, weight, price, category, req.params.id]);
        res.json({ message: 'Product updated' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to update product' });
    }
});

app.delete('/api/admin/products/:id', async (req, res) => {
    try {
        await dbQuery('DELETE FROM products WHERE id = ?', [req.params.id]);
        res.json({ message: 'Product removed' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to delete product' });
    }
});

// SIP PLANS
app.get('/api/admin/sip-plans', async (req, res) => {
    try {
        const plans = await dbQuery('SELECT id, plan_name, frequency, amount, active_users_count, active FROM sip_plans ORDER BY active DESC, created_at DESC');
        const totalActiveUsers = await dbQuery('SELECT COALESCE(SUM(active_users_count), 0) AS total FROM sip_plans WHERE active = 1');
        const totalCollected = await dbQuery("SELECT COALESCE(SUM(amount), 0) AS total FROM transactions WHERE type = 'SIP' AND status = 'Completed'");
        res.json({ plans, totalActiveUsers: totalActiveUsers[0]?.total || 0, totalCollected: totalCollected[0]?.total || 0 });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve SIP plans' });
    }
});

// REFERRALS
app.get('/api/admin/referrals', async (req, res) => {
    try {
        const items = await dbQuery(
            `SELECT r.id, ref.full_name AS referrer_name, refd.full_name AS referee_name, r.commission, r.created_at
             FROM referrals r
             JOIN users ref ON ref.id = r.referrer_id
             JOIN users refd ON refd.id = r.referee_id
             ORDER BY r.created_at DESC
             LIMIT 120`
        );
        const totalReferrals = await dbQuery('SELECT COUNT(*) AS total FROM referrals');
        const totalEarnings = await dbQuery('SELECT COALESCE(SUM(commission), 0) AS total FROM referrals');
        res.json({ items, totalReferrals: totalReferrals[0]?.total || 0, totalEarnings: totalEarnings[0]?.total || 0 });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to retrieve referrals' });
    }
});

// SETTINGS
app.get('/api/admin/settings/gold-price', async (req, res) => {
    try {
        const [setting] = await dbQuery('SELECT setting_value FROM settings WHERE setting_key = ?', ['gold_price']);
        res.json({ value: setting?.setting_value || '0' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to read gold price setting' });
    }
});

app.put('/api/admin/settings/gold-price', async (req, res) => {
    try {
        const { value } = req.body;
        await dbQuery('INSERT INTO settings (setting_key, setting_value) VALUES (?, ?) ON DUPLICATE KEY UPDATE setting_value = ?', ['gold_price', String(value), String(value)]);
        res.json({ message: 'Gold price updated' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Unable to save gold price' });
    }
});

const authRoutes = require('./routes/auth');

app.use('/api/auth', authRoutes);

app.listen(PORT, () => {
    console.log(`GOLDe5 Backend Server running on port ${PORT}`);
});
