# E-Commerce System

## About the Project

E-Commerce System is a console-based Python application designed to simulate an online shopping system. The project allows administrators to manage products, categories, customers and orders, while customers can browse products, manage their shopping carts and place orders.

The project is developed using Object-Oriented Programming (OOP) and JSON files for data storage.

## Admin Features

- Add, update and delete products
- Manage product categories
- Search and view products
- View customer information
- Block and unblock customers
- Manage orders and update their statuses
- View store statistics and revenue

## Customer Features

- Register and log in
- Browse and search products
- Filter products by category, price and availability
- Sort products by price
- Add and remove products from the shopping cart
- Update product quantities
- Place and cancel orders
- View order history
- Update profile information
- Change password

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling
- UUID
- Datetime

## Project Structure

```
E-CommerceSystem/
├── models/
├── services/
├── repositories/
├── database/
├── utils/
├── exceptions/
├── console/
├── main.py
└── README.md
```

## Folder Description

**models:** Contains the classes representing users, administrators, customers, products, categories, carts and orders.

**services:** Contains the business logic and manages operations between models and repositories.

**repositories:** Handles reading, writing, updating and deleting data in JSON files.

**database:** Stores users, products, categories, carts and orders.

**utils:** Contains reusable helper functions, validators and initial database setup.

**exceptions:** Contains custom exception classes for handling errors.

**console:** Contains interactive menus for administrators and customers.

**main.py:** The starting point of the application.

## OOP Principles

- **Inheritance:** Admin and Customer inherit common functionality from the User class.
- **Encapsulation:** Private attributes, getters and setters provide controlled access to data.
- **Polymorphism:** Admin and Customer override inherited methods.
- **Abstraction:** Services hide complex implementation details behind simpler methods.
- **Composition:** Customers contain shopping carts, and orders contain order items.

## Data Management

All information is stored in JSON files. Objects are converted into dictionaries using `toDict()` and reconstructed using `fromDict()`.

The repository implements CRUD operations: Create, Read, Update and Delete.

The system also includes input validation, automatic ID generation, stock management, soft deletion and order status validation.

## How to Run

1. Install Python 3.
2. Open the project folder in a terminal.
3. Run the following command:

```
python main.py
```

4. Log in as an administrator or register as a customer.

No external libraries are required.

## Project Purpose

The purpose of this project is to demonstrate practical knowledge of Python, object-oriented programming, modular architecture, data validation and database management.

This project was developed for educational purposes as part of the Python course at STEP IT Academy. It is intended for local use with fictional credentials, as passwords are currently stored in plaintext.
