CREATE TABLE IF NOT EXISTS transactions (
	id INT AUTO_INCREMENT PRIMARY KEY,
	transaction_type ENUM('income', 'expense') NOT NULL,
	amount DECIMAL(12, 2) NOT NULL,
	category VARCHAR(100) NOT NULL,
	description VARCHAR(255) NOT NULL,
	transaction_date DATE NOT NULL,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	CONSTRAINT chk_transaction_amount CHECK (amount > 0)
);
