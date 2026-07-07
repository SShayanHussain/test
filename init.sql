-- Create the records table
CREATE TABLE records (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    value INTEGER NOT NULL,
    status VARCHAR(50) NOT NULL
);

-- Insert 3 sample rows
INSERT INTO records (name, value, status) VALUES
('Record A', 100, 'active'),
('Record B', 250, 'pending'),
('Record C', 500, 'completed');
