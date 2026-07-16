-- =====================================================
-- MAGALETAS ERP
-- BASE DE DATOS - MÓDULO PRODUCTOS
-- PostgreSQL
-- =====================================================

-- ===========================================
-- TABLA CATEGORIAS
-- ===========================================

CREATE TABLE categorias (

    id SERIAL PRIMARY KEY,

    nombre VARCHAR(100) NOT NULL UNIQUE,

    estado BOOLEAN DEFAULT TRUE

);

-- ===========================================
-- TABLA PRODUCTOS
-- ===========================================

CREATE TABLE productos (

    id SERIAL PRIMARY KEY,

    referencia VARCHAR(30) NOT NULL UNIQUE,

    nombre VARCHAR(150) NOT NULL,

    categoria_id INTEGER NOT NULL,

    descripcion TEXT,

    foto_principal VARCHAR(255),

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_categoria
        FOREIGN KEY (categoria_id)
        REFERENCES categorias(id)

);

-- ===========================================
-- TABLA VARIANTES
-- ===========================================

CREATE TABLE variantes (

    id SERIAL PRIMARY KEY,

    producto_id INTEGER NOT NULL,

    color VARCHAR(50) NOT NULL,

    talla VARCHAR(10) NOT NULL,

    stock INTEGER NOT NULL DEFAULT 0,

    CONSTRAINT fk_producto
        FOREIGN KEY (producto_id)
        REFERENCES productos(id)

);

-- ===========================================
-- TABLA IMAGENES
-- ===========================================

CREATE TABLE imagenes_producto (

    id SERIAL PRIMARY KEY,

    producto_id INTEGER NOT NULL,

    ruta VARCHAR(255) NOT NULL,

    orden INTEGER DEFAULT 1,

    CONSTRAINT fk_imagen_producto
        FOREIGN KEY (producto_id)
        REFERENCES productos(id)

);