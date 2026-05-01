<?php
// Include the secure database connection and headers configuration
require_once 'db.php';

// Only allow POST requests
if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    http_response_code(405); // Method Not Allowed
    echo json_encode(["status" => "error", "message" => "Only POST method is allowed"]);
    exit();
}

// Get the raw POST data (since frontend is sending JSON payload)
$json = file_get_contents('php://input');
$data = json_decode($json, true);

// Extract and sanitize inputs
$name = isset($data['name']) ? trim($data['name']) : '';
$email = isset($data['email']) ? trim($data['email']) : '';
$password = isset($data['password']) ? trim($data['password']) : '';

// Validation
if (empty($name) || empty($email) || empty($password)) {
    http_response_code(400); // Bad Request
    echo json_encode(["status" => "error", "message" => "All fields (name, email, password) are required"]);
    exit();
}

if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400); 
    echo json_encode(["status" => "error", "message" => "Invalid email format"]);
    exit();
}

try {
    // 1. Check if the email already exists
    // Prepare statement to prevent SQL injection
    $check_stmt = $conn->prepare("SELECT id FROM users WHERE email = ?");
    $check_stmt->bind_param("s", $email);
    $check_stmt->execute();
    $check_stmt->store_result();
    
    if ($check_stmt->num_rows > 0) {
        $check_stmt->close();
        http_response_code(409); // Conflict
        echo json_encode(["status" => "email_exists", "message" => "The email is already registered."]);
        exit();
    }
    $check_stmt->close();

    // 2. Hash the password securely
    $hashed_password = password_hash($password, PASSWORD_BCRYPT);

    // 3. Insert the new user
    $insert_stmt = $conn->prepare("INSERT INTO users (name, email, password, created_at) VALUES (?, ?, ?, NOW())");
    $insert_stmt->bind_param("sss", $name, $email, $hashed_password);
    
    if ($insert_stmt->execute()) {
        http_response_code(201); // Created
        echo json_encode([
            "status" => "success", 
            "message" => "Account created successfully.",
            "user_id" => $insert_stmt->insert_id
        ]);
    } else {
        throw new Exception("Error executing insert statement.");
    }
    
    $insert_stmt->close();

} catch (Exception $e) {
    http_response_code(500); 
    echo json_encode(["status" => "error", "message" => "Failed to create account.", "debug" => $e->getMessage()]);
}

$conn->close();
?>
