-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 003
-- PEDIDOS
-- ==========================================

CREATE TABLE IF NOT EXISTS pedidos (

    id SERIAL PRIMARY KEY,

    numero VARCHAR(20) UNIQUE NOT NULL,

    cliente VARCHAR(200) NOT NULL,

    telefono VARCHAR(30),

    direccion TEXT,

    ciudad VARCHAR(100),

    asesor VARCHAR(100),

    estado VARCHAR(30) DEFAULT 'PENDIENTE',

    subtotal NUMERIC(12,2) DEFAULT 0,

    envio NUMERIC(12,2) DEFAULT 0,

    total NUMERIC(12,2) DEFAULT 0,

    observaciones TEXT,

    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_pedidos_numero
ON pedidos(numero);

CREATE INDEX IF NOT EXISTS idx_pedidos_estado
ON pedidos(estado);

CREATE INDEX IF NOT EXISTS idx_pedidos_fecha
ON pedidos(fecha);