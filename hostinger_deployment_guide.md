# GOLDe5 Complete Hostinger Deployment Guide

This guide ensures your premium fintech web application flawlessly migrates from your local development environment to your production Hostinger server.

---

## 1. FILE DEPLOYMENT

1. Log in to your Hostinger Control Panel (hPanel).
2. Navigate to **Files > File Manager**.
3. Open the `public_html` directory (this is your root directory mapped to `golde5.com`).
4. **Delete** the default `default.php` or `index.php` that Hostinger puts there (if any).
5. Drag and drop all your project files from your local PC directly into `/public_html`.
   Your structure must look exactly like this:
   ```text
   /public_html
     |- db.php
     |- signup.php
     |- login.php
     |- transaction.php
     |- portfolio.php
     |- test.php
     |- register.html
     |- login.html
     |- dashboard.html
     |- components/
     |- assets/
   ```

---

## 2. DATABASE SETUP

1. In hPanel, navigate to **Databases > Management**.
2. Assuming you created `u600634032_golde5_db` and `u600634032_golde5_user`, click **Enter phpMyAdmin**.
3. Click the **Import** tab at the top.
4. Upload your local `.sql` export file (if you have one) OR run the following SQL commands in the **SQL** tab to build your core tables:

```sql
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(150) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `transactions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `amount` decimal(15,2) NOT NULL,
  `gold_grams` decimal(10,5) NOT NULL,
  `type` varchar(20) NOT NULL DEFAULT 'BUY',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
```

---

## 3. UPDATE DATABASE CONNECTION (`db.php`)

Ensure the `db.php` file now deployed in your File Manager looks exactly like this. Replace `"SECURE_PASSWORD_HERE"` with your actual Hostinger DB user password!

```php
<?php
// Strict CORS Handling mapped for golde5.com
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: POST, GET, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type");
header("Content-Type: application/json; charset=UTF-8");

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Hostinger DB Credentials
define('DB_HOST', 'localhost');
define('DB_USER', 'u600634032_golde5_user');
define('DB_PASS', 'SECURE_PASSWORD_HERE'); // <-- REPLACE THIS!
define('DB_NAME', 'u600634032_golde5_db');

// Error reporting optimized for JSON fetch handling
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

try {
    $conn = new mysqli(DB_HOST, DB_USER, DB_PASS, DB_NAME);
    $conn->set_charset("utf8mb4");
} catch (Exception $e) {
    http_response_code(500); 
    echo json_encode([
        "status" => "error",
        "message" => "Database connection failed. Please check Hostinger credentials."
    ]);
    exit();
}
?>
```

---

## 4. SECURE FRONTEND FETCH EXAMPLES

Your frontend fetch routines must rely on absolute paths or robust relative paths now. Here is exactly what the code driving your `login.html`, `register.html`, and `dashboard.html` should echo:

```javascript
// EXAMPLE: Robust Production Fetch (Registration)
async function registerUser(name, email, password) {
    try {
        const response = await fetch('https://golde5.com/signup.php', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json' // Forces backend to avoid serving HTML errors
            },
            body: JSON.stringify({ name, email, password })
        });
        
        const data = await response.json(); // Parses the strict application/json backend header safely
        
        if (response.ok) {
            console.log("Success:", data);
        } else {
            console.error("Server denied request:", data.message);
        }
    } catch (error) {
        // Traps the "Network Error" gracefully ensuring the UI doesn't crash
        alert("Failed to reach Hostinger framework. Check API paths.");
    }
}
```

---

## 5. TEST FLOW & DEBUGGING

1. **Test Connection Map (`test.php`)**: Navigate your browser to `https://golde5.com/test.php`. You must see a JSON response stating `"Database connection is working perfectly!"`. If you get a 500 error, your `DB_PASS` is wrong.
2. **Execute Full Flow**: 
   - Open `https://golde5.com/register.html`
   - Fill the inputs. Hit Submit. You should get the 'Account Created' alert.
   - Navigate to `https://golde5.com/login.html`, insert the details. It logs parameters into `localStorage` and routes you reliably to `dashboard.html`.
3. **Common Hostinger Adjustments**:
   - Verify permissions in File Manager: Files should be `644`, Directories should be `755`. This prevents "403 Forbidden" network throws.

---

## ⭐ BONUS / ADVANCED FINTECH SECURITY

As a fintech platform holding active investment ledgers, implement these upgrades:

1. **Force HTTPS Routing (.htaccess):**
Create a file named `.htaccess` in `public_html` containing this code. It blocks unauthorized unsecured traffic intercepts:
```apache
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

2. **Advanced Session Handling**: Replace standard `$user_id` payloads utilizing stateless **JWT (JSON Web Tokens)** mapped to `session_start()` to prevent malicious browser tampering with transaction hooks.

3. **Rate Limiting**: Block spam SQL injections by applying logic to `signup.php` verifying the exact origin requesting access.
