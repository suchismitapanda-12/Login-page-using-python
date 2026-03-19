USE invigilation;

DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50),
    cgpa FLOAT
);

INSERT INTO users (username, password, cgpa)
VALUES 
('suchi', '1234', 8.5),
('suprit', 'abcd', 7.8);