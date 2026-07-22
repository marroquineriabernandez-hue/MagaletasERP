-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 009
-- USUARIOS
-- ==========================================

CREATE TABLE IF NOT EXISTS usuarios (

    id SERIAL PRIMARY KEY,

    nombre VARCHAR(150) NOT NULL,

    usuario VARCHAR(50) NOT NULL UNIQUE,

    password VARCHAR(255) NOT NULL,

    rol VARCHAR(30) NOT NULL,

    activo BOOLEAN DEFAULT TRUE,

    ultimo_acceso TIMESTAMP,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_usuarios_usuario
ON usuarios(usuario);

CREATE INDEX IF NOT EXISTS idx_usuarios_rol
ON usuarios(rol);