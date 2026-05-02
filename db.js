// Database Connection - db.js
const mysql = require('mysql2/promise');
require('dotenv').config();

// Create MySQL Connection Pool
const pool = mysql.createPool({
    host: process.env.MYSQL_HOST || 'localhost',
    user: process.env.MYSQL_USER || 'root',
    password: process.env.MYSQL_PASSWORD || '',
    database: process.env.MYSQL_DATABASE || 'golde5_db',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0,
    enableKeepAlive: true,
    keepAliveInitialDelayMs: 0
});

// Helper function to execute queries
async function query(sql, values) {
    const connection = await pool.getConnection();
    try {
        const [results] = await connection.execute(sql, values);
        return results;
    } catch (error) {
        console.error('Database Query Error:', error);
        throw error;
    } finally {
        connection.release();
    }
}

// Test database connection
pool.getConnection()
    .then(() => console.log('✓ MySQL Database Connected'))
    .catch(err => console.error('✗ MySQL Connection Error:', err));

module.exports = { pool, query };
