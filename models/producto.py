from database.producto_repository import ProductoRepository


class ProductoModel:

    def __init__(self):

        self.repository = ProductoRepository()

    # ==========================================
    # CREAR PRODUCTO
    # ==========================================

    def crear_producto(
        self,
        referencia,
        nombre,
        categoria_id,
        descripcion,
        foto_principal
    ):

        return self.repository.insertar_producto(

            referencia,

            nombre,

            categoria_id,

            descripcion,

            foto_principal

        )

    # ==========================================
    # LISTAR PRODUCTOS
    # ==========================================

    def listar_productos(self):

        return self.repository.listar_productos()

    # ==========================================
    # BUSCAR PRODUCTOS
    # ==========================================

    def buscar_productos(self, texto):

        return self.repository.buscar_productos(texto)

    # ==========================================
    # LISTAR CATEGORÍAS
    # ==========================================

    def listar_categorias(self):

        return self.repository.listar_categorias()



    # ==========================================
    # OBTENER PRODUCTO
    # ==========================================

    def obtener_producto(self, producto_id):

        return self.repository.obtener_producto(producto_id)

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

        return self.repository.actualizar_producto(
            producto_id,
            referencia,
            nombre,
            categoria_id,
            descripcion,
            foto_principal
        )
    # ==========================================
    # VALIDAR REFERENCIA
    # ==========================================

    def existe_referencia(self, referencia):

        return self.repository.existe_referencia(referencia)