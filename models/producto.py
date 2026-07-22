from database.producto_repository import ProductoRepository


class ProductoModel:

    def __init__(self):
        self.repository = ProductoRepository()

    def crear_producto(self, referencia, nombre, categoria_id, descripcion, foto_principal):
        return self.repository.insertar_producto(
            referencia,
            nombre,
            categoria_id,
            descripcion,
            foto_principal
        )

    def listar_productos(self):
        return self.repository.listar_productos()

    def buscar_productos(self, texto):
        return self.repository.buscar_productos(texto)

    def listar_categorias(self):
        return self.repository.listar_categorias()

    def obtener_producto(self, producto_id):
        return self.repository.obtener_producto(producto_id)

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

    def eliminar_producto(self, producto_id):
        return self.repository.eliminar_producto(producto_id)

    def existe_referencia(self, referencia):
        return self.repository.existe_referencia(referencia)
