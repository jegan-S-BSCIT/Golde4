<?php
// Include the secure database connection and headers configuration
require_once 'db.php';

// Only allow POST requests
if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    http_response_code(405); 
    echo json_encode(["status" => "error", "message" => "Only POST method is allowed"]);
    exit();
}

// Get the raw POST data 
$json = file_get_contents('php://input');
$data = json_decode($json, true);

// Extract and sanitize inputs
$email = isset($data['email']) ? trim($data['email']) : '';
$password = isset($data['password']) ? trim($data['password']) : '';

// Basic validation
if (empty($email) || empty($password)) {
    http_response_code(400); 
    echo json_encode(["status" => "error", "message" => "Email and password are required"]);
    exit();
}

try {
    // 1. Fetch user data by email
    $stmt = $conn->prepare("SELECT id, name, password FROM users WHERE email = ?");
    $stmt->bind_param("s", $email);
    $stmt->execute();
    $result = $stmt->get_result();

    // Check if user exists
    if ($result->num_rows === 0) {
        http_response_code(404); // Not Found
        echo json_encode(["status" => "user_not_found", "message" => "No account found with this email."]);
        $stmt->close();
        exit();
    }

    $user = $result->fetch_assoc();
    $stmt->close();

    // 2. Verify password with the hashed password stored in DB
    if (password_verify($password, $user['password'])) {
        // Correct Password
        http_response_code(200); // OK
        echo json_encode([
            "status" => "success",
            "message" => "Login successful",
            "user_id" => (int)$user['id'],
            "name" => $user['name']
        ]);
        
        // BONUS: Here you might want to start a session or generate a JWT token
        // session_start();
        // $_SESSION['user_id'] = $user['id'];
        
    } else {
        // Wrong Password
        http_response_code(401); // Unauthorized
        echo json_encode(["status" => "wrong_password", "message" => "Incorrect password."]);
    }

} catch (Exception $e) {
    http_response_code(500); 
    echo json_encode(["status" => "error", "message" => "Login process failed.", "debug" => $e->getMessage()]);
}

$conn->close();
?>
