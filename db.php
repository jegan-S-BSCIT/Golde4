<?php
// Set CORS headers to allow requests from the frontend
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: POST, GET, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type");
header("Content-Type: application/json; charset=UTF-8");

// Handle preflight OPTIONS request
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Database Configuration
define('DB_HOST', 'localhost');
define('DB_USER', 'u600634032_golde5_user');
define('DB_PASS', 'Golde5@252627'); // >>> REPLACE WITH ACTUAL PASSWORD <<<
define('DB_NAME', 'u600634032_golde5_db');

// Enable error reporting for MySQLi (Throws Exceptions for errors allowing us to catch them)
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

try {
    // Create connection
    $conn = new mysqli(DB_HOST, DB_USER, DB_PASS, DB_NAME);
    
    // Set charset to ensure proper handling of characters
    $conn->set_charset("utf8mb4");

} catch (Exception $e) {
    // Return structured JSON response strictly instead of standard HTML error
    http_response_code(500); // Internal Server Error
    echo json_encode([
        "status" => "error",
        "message" => "Database connection failed.",
        "debug_error" => $e->getMessage() // Note: You might want to hide detailed errors in production
    ]);
    exit(); // Terminate script execution on DB failure
}
?>
