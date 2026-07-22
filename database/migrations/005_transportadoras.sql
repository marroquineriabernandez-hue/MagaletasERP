-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 005
-- TRANSPORTADORAS
-- ==========================================

CREATE TABLE IF NOT EXISTS transportadoras (

    id SERIAL PRIMARY KEY,

    nombre VARCHAR(100) NOT NULL UNIQUE,

    telefono VARCHAR(30),

    contacto VARCHAR(100),

    sitio_web VARCHAR(200),

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_transportadoras_nombre
ON transportadoras(nombre);