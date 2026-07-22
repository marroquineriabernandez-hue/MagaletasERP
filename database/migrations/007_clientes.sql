-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 007
-- CLIENTES
-- ==========================================

CREATE TABLE IF NOT EXISTS clientes (

    id SERIAL PRIMARY KEY,

    nombre VARCHAR(200) NOT NULL,

    documento VARCHAR(30),

    telefono VARCHAR(30) NOT NULL,

    telefono2 VARCHAR(30),

    correo VARCHAR(150),

    direccion TEXT,

    barrio VARCHAR(100),

    ciudad VARCHAR(100),

    departamento VARCHAR(100),

    pais VARCHAR(100) DEFAULT 'Colombia',

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_clientes_telefono
ON clientes(telefono);

CREATE INDEX IF NOT EXISTS idx_clientes_nombre
ON clientes(nombre);

CREATE INDEX IF NOT EXISTS idx_clientes_ciudad
ON clientes(ciudad);