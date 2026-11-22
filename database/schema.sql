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
CREATE TABLE IF NOT EXISTS budgets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    period_name VARCHAR(100) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    planned_income DECIMAL(12, 2) NOT NULL,
    spending_limit DECIMAL(12, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_budget_dates CHECK (end_date >= start_date),
    CONSTRAINT chk_planned_income CHECK (planned_income >= 0),
    CONSTRAINT chk_spending_limit CHECK (spending_limit >= 0)
);

CREATE TABLE IF NOT EXISTS budget_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    budget_id INT NOT NULL,
    total_income DECIMAL(12, 2) NOT NULL,
    total_expenses DECIMAL(12, 2) NOT NULL,
    remaining_cash DECIMAL(12, 2) NOT NULL,
    remaining_budget DECIMAL(12, 2) NOT NULL,
    saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_history_budget
        FOREIGN KEY (budget_id)
        REFERENCES budgets(id)
        ON DELETE CASCADE
);
