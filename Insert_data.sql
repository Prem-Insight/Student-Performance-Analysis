USE ecommercedb;
-- STEP-1: INSERTING DATA INTO customers TABLE

INSERT INTO customers
(customer_name, city, email, registration_date)
VALUES
('Prem', 'Jaipur', 'Prem@gmail.com', '2015-01-25'),
('Ritik', 'Jhodpur', 'Ritik@gmail.com', '2015-09-25'),
('Kuashal', 'Karnal', 'Kuashal@gmail.com', '2014-11-25'),
('Sahil', 'Rohtak', 'Sahil@gmail.com', '2016-07-05'),
('Manish', 'Ajmer', 'Manish@gmail.com', '2017-01-28'),
('Noorinder', 'Suratgarh', 'Noor@gmail.com', '2017-06-25'),
('Mayank', 'Hanumangarh', 'mayank@gmail.com', '2016-09-08'),
('Piyush', 'Kota', 'Piyush@gmail.com', '2018-08-05');

--STEP-2: INSERTING DATA INTO Product TABLE

INSERT INTO Product
(Product_name, category, price, stock_quantity)
VALUES
('Laptop', 'Electronics', 55000, 10),
('T-shirt', 'Cloth', 599, 15),
('Rice-bag', 'grocery', 850, 10),
('Office-chair', 'Furniture', 4500, 20),
('Running Shoes', 'Footwear', 1850, 12),
('face Wash', 'Beauty', 250, 40),
('Cricket bat', 'Sports', 1200, 15),
('Fiction Novel', 'Books', 399, 20),
('Smart Watches', 'Fashion', 2999, 8),
('Mixer', 'kitchen', 3200, 8);

-- STEP-3: INSERTING DATA INTO orders TABLE

INSERT INTO orders
(order_id, customer_id, order_date, status)
VALUES
(101, 1, '2026-02-05 10:30:00', 'Delivered'),
(102, 2, '2025-03-15 10:20:00', 'Delivered'),
(103, 3, '2026-07-15 10:30:00', 'Pending'),
(104, 4, '2024-12-15 10:30:00', 'Pending'),
(105, 5, '2025-10-20 10:30:00', 'Cancelled'),
(106, 6, '2026-04-15 10:30:00', 'Delivered'),
(107, 7, '2026-02-05 10:30:00', 'Non-Delivered'),
(108, 8, '2026-02-05 10:37:10', 'Delivered'),
(109, 7, '2026-02-05 10:35:00', 'Cancelled'),
(110, 5, '2026-02-05 10:01:00', 'Delivered'),
(111, 4, '2026-12-04 10:25:00', 'Non-Delivered'),
(112, 3, '2025-09-25 10:35:00', 'Pending'),
(113, 5, '2026-08-01 10:00:00', 'Delivered'),
(114, 4, '2026-08-02 10:00:00', 'Pending'),
(115, 2, '2026-08-03 10:00:00', 'Delivered'),
(116, 4, '2026-08-04 10:00:00', 'Pending'),
(117, 6, '2026-08-05 10:00:00', 'Delivered'),
(118, 5, '2026-08-06 10:00:00', 'Cancelled'),
(119, 2, '2026-08-07 10:00:00', 'Delivered'),
(120, 6, '2026-08-08 10:00:00', 'Pending');

-- STEP-4: INSERTING DATA INTO orderdetails TABLE

INSERT INTO orderdetails
(order_detail_id, order_id, Product_id, quantity, unit_price)
VALUES
(1, 101, 1, 5, 55000.00),
(2, 102, 2, 5, 599.00),
(3, 103, 3, 4, 850.00),
(4, 104, 4, 3, 4500.00),
(5, 105, 5, 10, 1800.00),
(6, 106, 6, 15, 250.00),
(7, 107, 7, 8, 1200.00),
(8, 108, 8, 6, 399.00),
(9, 109, 9, 2, 2999.00),
(10, 110, 10, 1, 3200.00),
(11, 111, 5, 3, 1800.00),
(12, 112, 9, 9, 2999.00),
(13, 113, 4, 5, 4500.00),
(14, 114, 7, 3, 1200.00),
(15, 115, 1, 4, 55000.00),
(16, 116, 4, 2, 4500.00),
(17, 117, 5, 9, 1800.00),
(18, 118, 9, 18, 2999.00),
(19, 119, 2, 15, 599.00),
(20, 120, 1, 14, 55000.00);
