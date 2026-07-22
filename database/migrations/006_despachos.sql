-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 006
-- DESPACHOS
-- ==========================================

CREATE TABLE IF NOT EXISTS despachos (

    id SERIAL PRIMARY KEY,

    pedido_id INTEGER NOT NULL,

    transportadora_id INTEGER NOT NULL,

    numero_guia VARCHAR(100) UNIQUE,

    valor_envio NUMERIC(12,2) DEFAULT 0,

    estado VARCHAR(30) DEFAULT 'PENDIENTE',

    fecha_despacho TIMESTAMP,

    fecha_entrega TIMESTAMP,

    despachado_por VARCHAR(100),

    recibido_por VARCHAR(100),

    observaciones TEXT,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_despacho_pedido
        FOREIGN KEY (pedido_id)
        REFERENCES pedidos(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_despacho_transportadora
        FOREIGN KEY (transportadora_id)
        REFERENCES transportadoras(id)
        ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_despachos_pedido
ON despachos(pedido_id);

CREATE INDEX IF NOT EXISTS idx_despachos_guia
ON despachos(numero_guia);

CREATE INDEX IF NOT EXISTS idx_despachos_estado
ON despachos(estado);

CREATE INDEX IF NOT EXISTS idx_despachos_fecha
ON despachos(fecha_creacion);