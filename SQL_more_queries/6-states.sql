-- Creates the database hbtn_0d_usa if it does not exist yet
CREATE DATABASE IF NOT EXISTS hbtn_0d_usa;
-- Creates the table states in hbtn_0d_usa
CREATE TABLE IF NOT EXISTS hbtn_0d_usa.states (
id INT NOT NULL AUTO_INCREMENT UNIQUE PRIMARY KEY,
name VARCHAR(256) NOT NULL);
