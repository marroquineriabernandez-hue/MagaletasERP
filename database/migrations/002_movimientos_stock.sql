-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 002
-- MOVIMIENTOS DE INVENTARIO
-- ==========================================

CREATE TABLE IF NOT EXISTS movimientos_stock (

    id SERIAL PRIMARY KEY,

    variante_id INTEGER NOT NULL,

    tipo VARCHAR(30) NOT NULL,

    cantidad INTEGER NOT NULL,

    stock_anterior INTEGER NOT NULL,

    stock_nuevo INTEGER NOT NULL,

    documento VARCHAR(50),

    observacion TEXT,

    usuario VARCHAR(100),

    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_movimiento_variante
        FOREIGN KEY (variante_id)
        REFERENCES variantes(id)
        ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_mov_stock_variante
ON movimientos_stock(variante_id);

CREATE INDEX IF NOT EXISTS idx_mov_stock_fecha
ON movimientos_stock(fecha);

CREATE INDEX IF NOT EXISTS idx_mov_stock_tipo
ON movimientos_stock(tipo);