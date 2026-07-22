-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 004
-- DETALLE DE PEDIDOS
-- ==========================================

CREATE TABLE IF NOT EXISTS detalle_pedido (

    id SERIAL PRIMARY KEY,

    pedido_id INTEGER NOT NULL,

    variante_id INTEGER NOT NULL,

    referencia VARCHAR(30) NOT NULL,

    producto VARCHAR(200) NOT NULL,

    color VARCHAR(50),

    talla VARCHAR(10),

    cantidad INTEGER NOT NULL,

    precio_unitario NUMERIC(12,2) NOT NULL,

    subtotal NUMERIC(12,2) NOT NULL,

    observacion TEXT,

    CONSTRAINT fk_detalle_pedido
        FOREIGN KEY (pedido_id)
        REFERENCES pedidos(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_detalle_variante
        FOREIGN KEY (variante_id)
        REFERENCES variantes(id)
        ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_detalle_pedido
ON detalle_pedido(pedido_id);

CREATE INDEX IF NOT EXISTS idx_detalle_variante
ON detalle_pedido(variante_id);