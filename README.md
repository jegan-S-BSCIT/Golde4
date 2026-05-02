# GOLDe5 - Digital Gold Investment Platform

A premium fintech website where users can save money in gold, invest via SIP, buy gold/silver coins and bars, track portfolio, and withdraw funds.

## Features

- **User Authentication**: Secure login/registration with JWT
- **SIP Investments**: Daily, weekly, monthly automated investments
- **Gold Shop**: Purchase certified gold coins and bars
- **Portfolio Tracking**: Real-time portfolio value and transaction history
- **KYC Integration**: Aadhaar and PAN verification
- **Responsive Design**: Mobile and desktop optimized
- **Premium UI**: Gold and black fintech theme

## Tech Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Node.js, Express.js
- **Database**: MySQL
- **Authentication**: JWT + bcrypt
- **Security**: Password hashing, input validation

## Project Structure

```
golde5/
├── server.js              # Main backend server
├── db_schema.sql          # MySQL database schema
├── package.json           # Dependencies
├── .env.example           # Environment variables template
├── styles.css             # Global styles
├── app.js                 # Frontend JavaScript
├── index.html             # Landing page
├── login.html             # Login page
├── register.html          # Registration page
├── dashboard.html         # User dashboard
├── sip.html               # SIP investment page
├── shop.html              # Gold shop
├── profile.html           # User profile & KYC
└── README.md              # This file
```

## Setup Instructions

### 1. Prerequisites

- Node.js (v14 or higher)
- MySQL Server
- Git

### 2. Database Setup

1. Create a MySQL database named `u600634032_golde5_db`
2. Run the SQL schema:
   ```bash
   mysql -u root -p u600634032_golde5_db < db_schema.sql
   ```

### 3. Environment Configuration

1. Copy `.env.example` to `.env`
2. Update the MySQL connection details in `.env`:
   ```
   MYSQL_HOST=localhost
   MYSQL_USER=u600634032_golde5_user
   MYSQL_PASSWORD=Jegan252627
   MYSQL_DATABASE=u600634032_golde5_db
   JWT_SECRET=your_secure_jwt_secret_here
   ```

### 4. Install Dependencies

```bash
npm install
```

### 5. Start the Server

```bash
npm start
```

The server will run on `http://localhost:5000`

### 6. Access the Application

- **Landing Page**: `http://localhost:5000/index.html`
- **Login**: `http://localhost:5000/login.html`
- **Dashboard**: `http://localhost:5000/dashboard.html` (requires login)

## API Endpoints

### Authentication
- `POST /api/register` - User registration
- `POST /api/login` - User login

### Protected Routes (require JWT token)
- `GET /api/dashboard/:id` - Get user portfolio
- `POST /api/sip` - Create SIP investment
- `GET /api/transactions/:id` - Get user transactions
- `GET /api/products` - Get available products
- `POST /api/buy` - Purchase product

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### SIP Plans Table
```sql
CREATE TABLE sip_plans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    type ENUM('Daily', 'Weekly', 'Monthly', 'One-time') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Transactions Table
```sql
CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    gold_grams DECIMAL(8,3) NOT NULL,
    type ENUM('Buy', 'SIP', 'Withdrawal') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## Security Features

- **Password Hashing**: bcrypt with salt rounds
- **JWT Authentication**: Secure token-based auth
- **Input Validation**: Server-side validation
- **SQL Injection Protection**: Parameterized queries
- **CORS**: Cross-origin resource sharing enabled

## Development

### Running in Development Mode

```bash
npm run dev  # If you add nodemon to package.json
```

### Testing the API

Use tools like Postman or curl to test endpoints:

```bash
# Register a new user
curl -X POST http://localhost:5000/api/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:5000/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

## Deployment

### Production Deployment

1. Set `NODE_ENV=production` in environment
2. Use a process manager like PM2
3. Configure reverse proxy (nginx)
4. Set up SSL certificate
5. Use environment variables for sensitive data

### Docker Deployment (Optional)

```dockerfile
FROM node:14-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
EXPOSE 5000
CMD ["npm", "start"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support, email support@golde5.com or create an issue in the repository.

---

**GOLDe5** - Your trusted partner in digital gold investment. 🏆