-- create Tables
CREATE TABLE customers (
    id        SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL CHECK (full_name ~ '^[A-Za-z ''-]+$'), 
    email     VARCHAR(255) NOT NULL UNIQUE,
              CHECK (email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$')
); 

CREATE TABLE recipients (
  id          SERIAL PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  full_name   VARCHAR(100) NOT NULL CHECK (full_name ~ '^[A-Za-z ''-]+$'),
  email       VARCHAR(255) NOT NULL UNIQUE,
              CHECK (email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  UNIQUE      (id, customer_id)
);

CREATE TABLE transfers (
  transfer_id   SERIAL PRIMARY KEY,
  customer_id   INTEGER NOT NULL,
  recipient_id  INTEGER NOT NULL,
  amount        NUMERIC(10,2) NOT NULL CHECK (amount BETWEEN 10 AND 1000), 
  fee           NUMERIC(10,2) NOT NULL CHECK (fee >=2),  
  statuses      VARCHAR(10) NOT NULL DEFAULT 'PENDING'
                CHECK (statuses IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')),
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  FOREIGN KEY   (customer_id, recipient_id)
                REFERENCES recipients(customer_id, id)
  );


---Please Note : NUMERIC stores money exactly, 
---and the last foreign key stops a customer sending to someone else's recipient.