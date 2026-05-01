<?php
// Set CORS headers
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: POST, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type");
header("Content-Type: application/json; charset=UTF-8");

// Handle OPTIONS preflight
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

require_once 'db.php';

// Only allow POST (matching other API endpoints)
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["status" => "error", "message" => "Method not allowed"]);
    exit();
}

$json = file_get_contents('php://input');
$data = json_decode($json, true);

$user_id = isset($data['user_id']) ? intval($data['user_id']) : 0;

if ($user_id <= 0) {
    http_response_code(400);
    echo json_encode(["status" => "error", "message" => "Valid user ID is required."]);
    exit();
}

try {
    // Check if user exists
    $user_check = $conn->prepare("SELECT id FROM users WHERE id = ?");
    $user_check->bind_param("i", $user_id);
    $user_check->execute();
    $user_check->store_result();
    
    if ($user_check->num_rows === 0) {
        http_response_code(404);
        echo json_encode(["status" => "error", "message" => "User not found."]);
        $user_check->close();
        exit();
    }
    $user_check->close();

    // Query total investments and gold
    // Using IFNULL to return 0 instead of NULL when there are no transactions
    $stmt = $conn->prepare("SELECT 
            IFNULL(SUM(amount), 0) as total_invested, 
            IFNULL(SUM(gold_grams), 0) as total_gold 
        FROM transactions 
        WHERE user_id = ?");
        
    $stmt->bind_param("i", $user_id);
    $stmt->execute();
    $result = $stmt->get_result();
    
    $portfolio = $result->fetch_assoc();
    
    http_response_code(200);
    echo json_encode([
        "status" => "success",
        "total_invested" => floatval($portfolio['total_invested']),
        "total_gold" => floatval($portfolio['total_gold'])
    ]);

    $stmt->close();
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        "status" => "error", 
        "message" => "Failed to load portfolio.",
        "debug" => $e->getMessage() 
    ]);
}

$conn->close();
?>
