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

// Only allow POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["status" => "error", "message" => "Method not allowed"]);
    exit();
}

$json = file_get_contents('php://input');
$data = json_decode($json, true);

$user_id = isset($data['user_id']) ? intval($data['user_id']) : 0;
$amount = isset($data['amount']) ? floatval($data['amount']) : 0;
$type = isset($data['type']) ? trim($data['type']) : 'BUY';

if ($user_id <= 0 || $amount <= 0) {
    http_response_code(400);
    echo json_encode(["status" => "error", "message" => "Valid user ID and investment amount are required."]);
    exit();
}

// Ensure the user exists securely
try {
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

    // Calculate Gold Grams (MOCK RATE: ₹6000 per gram)
    // Rate shouldn't be hardcoded in production, but handled dynamically via API.
    $rate_per_gram = 6000.00;
    
    // Protect against floating point truncation issues
    $gold_grams = round($amount / $rate_per_gram, 5); 

    // Insert transaction
    // Schema expected: transactions (id, user_id, amount, gold_grams, type, created_at)
    $stmt = $conn->prepare("INSERT INTO transactions (user_id, amount, gold_grams, type, created_at) VALUES (?, ?, ?, ?, NOW())");
    $stmt->bind_param("idds", $user_id, $amount, $gold_grams, $type);
    
    if ($stmt->execute()) {
        http_response_code(201);
        echo json_encode([
            "status" => "success",
            "message" => "Transaction successful.",
            "gold_credited" => $gold_grams,
            "amount_deducted" => $amount
        ]);
    } else {
        throw new Exception("Transaction insertion failed: " . $stmt->error);
    }
    
    $stmt->close();
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        "status" => "error", 
        "message" => "Failed to process transaction.",
        "debug" => $e->getMessage() 
    ]);
}

$conn->close();
?>
