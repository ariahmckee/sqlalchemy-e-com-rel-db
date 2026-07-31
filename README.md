# SQLAlchemy E-Commerce Database Project

## Overview
This project was created for my Relational Databases & API REST Development module assignment.

The objective was to practice building a relational database using Python and SQLAlchemy by:

- Creating database tables
- Defining relationships
- Performing CRUD operations
- Querying data

While the original assignment used a simplified order structure, I redesigned the schema to better reflect how real e-commerce systems handle orders.

---

## Technologies Used

- Python
- SQLAlchemy
- SQLite

---

## Database Schema

### User
Stores customer information:

- `id`
- `name`
- `email`

Relationship:
- One user can have many orders

---

### Product
Stores product information:

- `id`
- `name`
- `price`

Relationship:
- Products can appear in many orders

---

### Order
Stores customer orders:

- `id`
- `user_id`

Relationship:
- Each order belongs to one user
- Each order can contain multiple products

---

### OrderItem
Acts as a junction table between Orders and Products.

This table allows:

- Multiple products per order
- Products appearing in multiple orders
- Product-specific quantity tracking
- Shipping status tracking

Fields:

- `id`
- `order_id`
- `product_id`
- `quantity`
- `shipped`

---

## Why I Changed the Original Schema

The original assignment structure stored:

- `user_id`
- `product_id`
- `quantity`

directly in the `Order` table.

This would limit each order to only one product.

I refactored the design using an `OrderItem` table to better match real-world e-commerce systems where:

- One user can place many orders
- One order can contain many products
- One product can appear in many orders
- Each product in an order can have its own quantity

---

## Features Implemented

### Create
- Added users
- Added products
- Added orders
- Added order items

### Read
- Display all users and their orders
- Display all products and their prices
- Display all products in each order

### Update
- Update product pricing

### Delete
- Delete users from database

### Bonus Features
- Track shipped/unshipped products
- Query all unshipped items
- Count the total number of orders per user

---

## How to Run

1. Install SQLAlchemy:

```bash
pip install sqlalchemy
```

2. Run the script:

```bash
python e-commerce-database.py
```

---

## Example Relationships

```text
User → Order → OrderItem ← Product
```

This structure better reflects real-world relational database design.

---

## Author
```text
Ariah McKee
```

Created as part of my software engineering bootcamp database coursework.
