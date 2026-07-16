INSERT INTO categorias (nombre)
VALUES
('Sandalias'),
('Sandalias Niña'),
('Bolsos'),
('Morrales'),
('Accesorios')
ON CONFLICT (nombre) DO NOTHING;