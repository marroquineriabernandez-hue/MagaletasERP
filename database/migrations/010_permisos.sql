-- ==========================================
-- MAGALETAS ERP
-- MIGRACIÓN 010
-- PERMISOS
-- ==========================================

CREATE TABLE IF NOT EXISTS permisos (

    id SERIAL PRIMARY KEY,

    usuario_id INTEGER NOT NULL,

    modulo VARCHAR(50) NOT NULL,

    ver BOOLEAN DEFAULT FALSE,

    crear BOOLEAN DEFAULT FALSE,

    editar BOOLEAN DEFAULT FALSE,

    eliminar BOOLEAN DEFAULT FALSE,

    imprimir BOOLEAN DEFAULT FALSE,

    CONSTRAINT fk_permiso_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_permiso_usuario
ON permisos(usuario_id);

CREATE INDEX IF NOT EXISTS idx_permiso_modulo
ON permisos(modulo);