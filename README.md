#  Mini Order Management API (FastAPI + MySQL)

# Create & Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp  .env            # update DATABASE_URL

# Create database in MySQL:
uvicorn app.main:app --reload
```

Default: http://127.0.0.1:8000

## Endpoints
- POST `/auth/register`  (name, email, password)
- POST `/auth/login`     (email, password)     //gives you : access token + refresh tokens
- POST `/auth/refresh`   (refresh_token)       //to refresh the access token
- POST `/orders`         (product_name, amount)
- GET  `/orders`         (?status=&from=&to=)
- PATCH `/orders/{id}/cancel`   



## Quick URL
```bash
# Register
curl -X POST http://127.0.0.1:8000/auth/register 
-H "Content-Type: application/json" 
-d {
  "name": "Prem",
  "email": "prem@example.com",
  "password": "123456"
}


# Login
curl -X POST http://127.0.0.1:8000/auth/login 
-H "Content-Type: application/json" 
-d {
  "email": "prem@example.com",
  "password": "123456"
}


# Create order
curl -X POST http://127.0.0.1:8000/orders 
-H "Authorization: Bearer YOUR_ACCESS_TOKEN" 
-H "Content-Type: application/json" 
-d {
  "product_name": "iPhone 16",
  "amount": 78000
}


# List orders
curl -X GET "http://127.0.0.1:8000/orders?status=pending"  
 -H "Authorization: Bearer $ACCESS"

# Cancel
curl -X PATCH http://127.0.0.1:8000/orders/1/cancel 
  -H "Authorization: Bearer $ACCESS"


# Refresh
curl -X POST http://127.0.0.1:8000/auth/refresh 
-H "Content-Type: application/json" 
-d '{"refresh_token":"YOUR_REFRESH_ACCESS_TOKEN"}'

