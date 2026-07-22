from models.producto import ProductoModel


class ProductoController:

    def __init__(self):

        self.modelo = ProductoModel()

    # ==========================================
    # GUARDAR PRODUCTO
    # ==========================================

    def guardar(
        self,
        referencia,
        nombre,
        categoria_id,
        descripcion,
        foto
    ):

        referencia = referencia.strip().upper()
        nombre = nombre.strip()

        if referencia == "":
            return False, "Debe ingresar una referencia."

        if nombre == "":
            return False, "Debe ingresar un nombre."

        if self.modelo.existe_referencia(referencia):
            return False, "La referencia ya existe."

        self.modelo.crear_producto(

            referencia,

            nombre,

            categoria_id,

            descripcion,

            foto

        )

        return True, "Producto guardado correctamente."



    # ==========================================
    # OBTENER PRODUCTO
    # ==========================================

    def obtener_producto(self, producto_id):

        return self.modelo.obtener_producto(producto_id)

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
        foto
    ):

        referencia = referencia.strip().upper()
        nombre = nombre.strip()

        if referencia == "":
            return False, "Debe ingresar una referencia."

        if nombre == "":
            return False, "Debe ingresar un nombre."

        ok = self.modelo.actualizar_producto(
            producto_id,
            referencia,
            nombre,
            categoria_id,
            descripcion,
            foto
        )

        if ok:
            return True, "Producto actualizado correctamente."

        return False, "No fue posible actualizar el producto."


    # ==========================================
    # ELIMINAR PRODUCTO
    # ==========================================

    def eliminar_producto(self, producto_id):

        ok = self.modelo.eliminar_producto(producto_id)

        if ok:
            return True, "Producto eliminado correctamente."

        return False, "No fue posible eliminar el producto."


    # ==========================================
    # LISTAR PRODUCTOS
    # ==========================================

    def listar_productos(self):

        return self.modelo.listar_productos()

    # ==========================================
    # BUSCAR PRODUCTOS
    # ==========================================

    def buscar_productos(self, texto):

        return self.modelo.buscar_productos(texto)

    # ==========================================
    # LISTAR CATEGORÍAS
    # ==========================================

    def listar_categorias(self):

        return self.modelo.listar_categorias()