<?php
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: GET, OPTIONS");
header("Content-Type: application/json; charset=UTF-8");

require_once 'db.php';

// If db.php executes without exiting, the connection variable $conn should be available and working
if (isset($conn) && $conn->ping()) {
    http_response_code(200);
    echo json_encode([
        "status" => "success",
        "message" => "Database connection is working perfectly!",
        "host" => DB_HOST,
        "database" => DB_NAME
    ]);
} else {
    http_response_code(500);
    echo json_encode([
        "status" => "error",
        "message" => "Database connection variable is not available."
    ]);
}
?>
