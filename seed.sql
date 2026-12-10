  -- Insert value -- seeding
INSERT INTO customers (full_name, email) VALUES
  ('Tariro Moyo',    'tariro@example.com'),
  ('Farai Ncube',    'farai@example.com'),
  ('Rudo Dube',      'rudo@example.com'),
  ('Tendai Sibanda', 'tendai@example.com'), 
  ('John Doe', 'johndoe@example.com'),
  ('Linda Chitoro', 'linda@example.com'); 
  
INSERT INTO recipients (customer_id, full_name, email) VALUES
  (4, 'Namatai Sibanda',    'namatai@example.com'),
  (6, 'George Chitoro',    'georgec@example.com'),
  (3, 'Mukudzei Mukombe',      'mukudzei@example.com'),
  (1, 'Nyasha Moyo', 'nyasha@example.com'), 
  (6, 'Joe Shumba', 'joe@example.com');

INSERT INTO transfers (customer_id, recipient_id, amount,fee, statuses, created_at) VALUES
  (4, 1, 100.00, 3.00, 'PAID', now() - interval '72 hours') ,
  (6,2, 200.00, 6.00, 'PAID', now() - interval '65 hours'), 
  (3,3, 300.00, 9.00, 'FAILED', now()  - interval ' 60 hours' ),
  (1,4, 1000.00, 30.00, 'PAID', now() -interval '45 hours'),
  (6,5, 90.00, 2.70, 'CANCELLED', now() -interval ' 31 hours'),
  (4, 1, 125.00, 3.75, 'PAID', now() - interval '1 day'),
  (6,5, 250.00, 7.50, 'PAID', now() -interval '18 hours'),
  (1,4, 500.00, 15.00, 'PENDING', now() -interval '14 hours'),
  (6,2, 54.00, 2.00, 'PAID', now() - interval '12 hours'), 
  (3,3, 750.00, 22.50, 'PENDING', now()  - interval '6 hours' ),
  (4, 1, 800.00, 24.00, 'CANCELLED', now() - interval '50 minutes'),
  (6,2, 150.00, 4.50, 'PAID', now() - interval '44 minutes'), 
  (6,5, 180.00, 5.40, 'FAILED', now() - interval '10 minutes'),
  (4, 1, 600.00, 18.00, 'PENDING', now() - interval '3 minutes');