INSERT INTO customers (full_name, email) VALUES
    ('Tariro Moyo',    'tariro@example.com'),
    ('Farai Ncube',    'farai@example.com'),
    ('Rudo Dube',      'rudo@example.com'),
    ('Tendai Sibanda', 'tendai@example.com');  -- never sends a transfer

INSERT INTO recipients (customer_id, full_name) VALUES
    (1, 'Chipo Moyo'),
    (1, 'Kuda Moyo'),
    (2, 'Nyasha Ncube'),
    (3, 'Simba Dube');

-- Dates are relative to now(), so the data stays recent on demo day.
INSERT INTO transfers (customer_id, recipient_id, amount, fee, total, status, created_at) VALUES
    (1, 1,   10.00,  2.00,   12.00, 'PENDING',   now() - interval '3 hours'),
    (1, 2,  100.00,  3.00,  103.00, 'PAID',      now() - interval '1 day'),
    (1, 1,  250.00,  7.50,  257.50, 'PAID',      now() - interval '40 days'),
    (1, 2,   50.00,  2.00,   52.00, 'CANCELLED', now() - interval '5 days'),
    (2, 3, 1000.00, 30.00, 1030.00, 'PAID',      now() - interval '2 hours'),
    (2, 3,  200.00,  6.00,  206.00, 'FAILED',    now() - interval '3 days'),
    (2, 3,   75.00,  2.25,   77.25, 'PENDING',   now() - interval '10 minutes'),
    (3, 4,  500.00, 15.00,  515.00, 'PENDING',   now() - interval '2 days'),
    (3, 4,   66.67,  2.00,   68.67, 'PAID',      now() - interval '4 hours'),
    (3, 4,  300.00,  9.00,  309.00, 'PAID',      now() - interval '70 days');