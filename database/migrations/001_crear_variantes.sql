-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 001
-- TABLA VARIANTES
-- ==========================================

ALTER TABLE variantes
ADD COLUMN IF NOT EXISTS precio NUMERIC(12,2) DEFAULT 0;

ALTER TABLE variantes
ADD COLUMN IF NOT EXISTS codigo_barras VARCHAR(50);

ALTER TABLE variantes
ADD COLUMN IF NOT EXISTS activo BOOLEAN DEFAULT TRUE;

CREATE INDEX IF NOT EXISTS idx_variantes_producto
ON variantes(producto_id);

CREATE INDEX IF NOT EXISTS idx_variantes_color
ON variantes(color);

CREATE INDEX IF NOT EXISTS idx_variantes_talla
ON variantes(talla);