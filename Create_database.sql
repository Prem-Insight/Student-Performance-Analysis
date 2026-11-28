CREATE DATABASE EcommerceDB;
USE EcommerceDB;


CREATE TABLE customers(
customer_id INT PRIMARY KEY auto_increment,
customer_name VARCHAR(50),
city VARCHAR(50),
email VARCHAR(100),
registration_date DATETIME
);

CREATE TABLE Product (
Product_id INT PRIMARY KEY auto_increment,
Product_name VARCHAR(50),
category VARCHAR(100),
price INT,
stock_quantity INT
);

CREATE TABLE orders (
order_id INT PRIMARY KEY ,
customer_id INT,
order_date DATETIME,
status VARCHAR(50),
FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE orderdetails(
order_detail_id INT PRIMARY KEY auto_increment,
order_id INT,
Product_id INT,
quantity INT,
unit_price DECIMAL(10,2) ,
FOREIGN KEY (order_id) REFERENCES orders(order_id),
FOREIGN KEY (Product_id) REFERENCES Product(Product_id)
) 



 


     
