-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 008
-- RELACIÓN PEDIDOS - CLIENTES
-- ==========================================

ALTER TABLE pedidos
ADD COLUMN IF NOT EXISTS cliente_id INTEGER;

ALTER TABLE pedidos
ADD CONSTRAINT fk_pedidos_cliente
FOREIGN KEY (cliente_id)
REFERENCES clientes(id)
ON DELETE RESTRICT;