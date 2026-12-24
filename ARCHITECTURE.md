# Architecture - Tomato Live

## System Flow
User Browser
  -> index.html (menu, cart, login, spin and win)
  -> Python Backend app.py (API)
  -> SQLite Database (orders saved)
  -> Render (live hosting)

## Components
- Frontend: index.html - shows menu, cart, orders, admin dashboard
- Backend: app.py - receives orders, validates status, returns JSON
- Database: SQLite - stores order id, items, total, name, phone, address, payment, status
- Deployment: Render - runs app.py and gives live link

## Order Lifecycle
PLACED -> PREPARING -> READY -> DELIVERED
Any stage -> CANCELLED

## API Design
- POST /api/orders - create a new order
- GET /api/orders - get all orders
- GET /api/orders/<id> - get one order
- PATCH /api/orders/<id> - update order status
- Invalid status returns 400, missing order returns 404

## Future
Real payment gateway, restaurant login, rider assignment, live location tracking.
