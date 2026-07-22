from database.connection import Database


class ProductoRepository:

    def __init__(self):
        self.db = Database()

    # ==========================================
    # INSERTAR PRODUCTO
    # ==========================================

    def insertar_producto(
        self,
        referencia,
        nombre,
        categoria_id,
        descripcion,
        foto_principal
    ):

        conexion = self.db.connect()

        if conexion is None:
            return None

        try:

            cursor = conexion.cursor()

            sql = """
                INSERT INTO productos
                (
                    referencia,
                    nombre,
                    categoria_id,
                    descripcion,
                    foto_principal
                )
                VALUES (%s,%s,%s,%s,%s)
                RETURNING id;
            """

            cursor.execute(
                sql,
                (
                    referencia,
                    nombre,
                    categoria_id,
                    descripcion,
                    foto_principal
                )
            )

            producto_id = cursor.fetchone()["id"]

            conexion.commit()

            return producto_id

        except Exception as e:

            conexion.rollback()

            print("Error al insertar producto:", e)

            return None

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # LISTAR PRODUCTOS
    # ==========================================

    def listar_productos(self):

        conexion = self.db.connect()

        if conexion is None:
            return []

        try:

            cursor = conexion.cursor()

            sql = """
                SELECT
                    p.id,
                    p.referencia,
                    p.nombre,
                    c.nombre AS categoria,
                    p.descripcion,
                    p.foto_principal
                FROM productos p
                INNER JOIN categorias c
                    ON c.id = p.categoria_id
                ORDER BY p.referencia;
            """

            cursor.execute(sql)

            return cursor.fetchall()

        except Exception as e:

            print("Error al listar productos:", e)

            return []

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # BUSCAR PRODUCTOS
    # ==========================================

    def buscar_productos(self, texto):

        conexion = self.db.connect()

        if conexion is None:
            return []

        try:

            cursor = conexion.cursor()

            sql = """
                SELECT
                    p.id,
                    p.referencia,
                    p.nombre,
                    c.nombre AS categoria,
                    p.descripcion,
                    p.foto_principal
                FROM productos p
                INNER JOIN categorias c
                    ON c.id = p.categoria_id
                WHERE
                    UPPER(p.referencia) LIKE UPPER(%s)
                    OR
                    UPPER(p.nombre) LIKE UPPER(%s)
                ORDER BY p.referencia;
            """

            buscar = f"%{texto}%"

            cursor.execute(sql, (buscar, buscar))

            return cursor.fetchall()

        except Exception as e:

            print("Error al buscar productos:", e)

            return []

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # LISTAR CATEGORÍAS
    # ==========================================

    def listar_categorias(self):

        conexion = self.db.connect()

        if conexion is None:
            return []

        try:

            cursor = conexion.cursor()

            sql = """
                SELECT
                    id,
                    nombre
                FROM categorias
                WHERE estado = TRUE
                ORDER BY nombre;
            """

            cursor.execute(sql)

            return cursor.fetchall()

        except Exception as e:

            print("Error al listar categorías:", e)

            return []

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # VALIDAR REFERENCIA
    # ==========================================



    # ==========================================
    # OBTENER PRODUCTO
    # ==========================================

    def obtener_producto(self, producto_id):

        conexion = self.db.connect()

        if conexion is None:
            return None

        try:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT *
                FROM productos
                WHERE id = %s;
            """, (producto_id,))

            return cursor.fetchone()

        except Exception as e:

            print("Error al obtener producto:", e)

            return None

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # ACTUALIZAR PRODUCTO
    # ==========================================

    def actualizar_producto(
        self,
        producto_id,
        referencia,
        nombre,
        categoria_id,
        descripcion,
        foto_principal
    ):

        conexion = self.db.connect()

        if conexion is None:
            return False

        try:

            cursor = conexion.cursor()

            cursor.execute("""
                UPDATE productos
                SET referencia=%s,
                    nombre=%s,
                    categoria_id=%s,
                    descripcion=%s,
                    foto_principal=%s
                WHERE id=%s;
            """, (
                referencia,
                nombre,
                categoria_id,
                descripcion,
                foto_principal,
                producto_id
            ))

            conexion.commit()

            return True

        except Exception as e:

            conexion.rollback()
            print("Error al actualizar producto:", e)
            return False

        finally:

            cursor.close()
            self.db.close()

    # ==========================================
    # ELIMINAR PRODUCTO
    # ==========================================

    def eliminar_producto(self, producto_id):

        conexion = self.db.connect()

        if conexion is None:
            return False

        try:

            cursor = conexion.cursor()

            cursor.execute("""
                DELETE FROM productos
                WHERE id=%s;
            """, (producto_id,))

            conexion.commit()

            return True

        except Exception as e:

            conexion.rollback()
            print("Error al eliminar producto:", e)
            return False

        finally:

            cursor.close()
            self.db.close()

    def existe_referencia(self, referencia):

        conexion = self.db.connect()

        if conexion is None:
            return False

        try:

            cursor = conexion.cursor()

            sql = """
                SELECT id
                FROM productos
                WHERE UPPER(referencia)=UPPER(%s);
            """

            cursor.execute(sql, (referencia.strip(),))

            resultado = cursor.fetchone()

            return resultado is not None

        except Exception as e:

            print("Error validando referencia:", e)

            return False

        finally:

            cursor.close()
            self.db.close()