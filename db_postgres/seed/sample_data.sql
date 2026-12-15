-- Sample calculations for testing. Run manually (not part of init/):
--   Get-Content db_postgres\seed\sample_data.sql | podman exec -i calculator-db psql -U calculator -d calculator
INSERT INTO calculations (operation, a, b, result, created_at) VALUES
    ('add',       2,    3,     5,     now() - interval '6 hours'),
    ('add',       2.5,  4,     6.5,   now() - interval '5 hours'),
    ('subtract',  10,   4,     6,     now() - interval '4 hours'),
    ('subtract',  3,    8,    -5,     now() - interval '3 hours'),
    ('multiply',  6,    7,     42,    now() - interval '2 hours'),
    ('multiply',  1.5,  4,     6,     now() - interval '1 hour'),
    ('+',         100,  250.5, 350.5, now() - interval '30 minutes'),
    ('*',         12,   12,    144,   now());
