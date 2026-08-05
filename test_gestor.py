import unittest
from Cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from GestorClientes import GestorClientes

class TestGestorClientes(unittest.TestCase):

    def setUp(self):
        # Configuración inicial para las pruebas unitarias.
        self.gestor = GestorClientes()
        self.gestor.crearCliente("Regular", 1, "Carlos Pérez", "carlos@gmail.com", "912345678", "Av. Providencia 123", 50)

    def test_crear_cliente_regular(self):
        cliente = self.gestor.buscar_cliente(1)
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.getNombre(), "Carlos Pérez")
        self.assertEqual(cliente.getPuntos_Acumulados(), 50)

    def test_crear_cliente_premium(self):
        self.gestor.crearCliente("Premium", 2, "María Soto", "maria@gmail.com", "987654321", "Las Condes 456", "Gold", 15)
        cliente = self.gestor.buscar_cliente(2)
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.getNivelMembresia(), "Gold")
        self.assertEqual(cliente.getPorcentajeDescuento(), 15)

    def test_crear_cliente_corporativo(self):
        self.gestor.crearCliente("Corporativo", 3, "TechCorp", "contacto@techcorp.cl", "955555555", "Vitacura 789", "Tech Solutions", 5000000)
        cliente = self.gestor.buscar_cliente(3)
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.getEmpresa(), "Tech Solutions")
        self.assertEqual(cliente.getLimiteCredito(), 5000000)

    def test_validacion_email_invalido(self):
        with self.assertRaises(ValueError):
            self.gestor.crearCliente("Regular", 4, "Juan", "correoinvalido.com", "911111111", "Calle Falsa 123", 10)

    def test_editar_cliente(self):
        self.gestor.editar_cliente(1, "Regular", "Carlos Actualizado", "carlos.nuevo@gmail.com", "912345678", "Av. Providencia 123", 100)
        cliente = self.gestor.buscar_cliente(1)
        self.assertEqual(cliente.getNombre(), "Carlos Actualizado")
        self.assertEqual(cliente.getEmail(), "carlos.nuevo@gmail.com")
        self.assertEqual(cliente.getPuntos_Acumulados(), 100)
        
        # Guardamos los archivos automáticamente al finalizar esta prueba
        self.gestor.guardar_clientes_csv()
        self.gestor.guardar_clientes_txt()

    def test_eliminar_cliente(self):
        self.gestor.eliminar_cliente(1)
        cliente = self.gestor.buscar_cliente(1)
        self.assertIsNone(cliente)

    def test_cliente_no_encontrado_excepcion(self):
        with self.assertRaises(ValueError):
            self.gestor.eliminar_cliente(999)

if __name__ == "__main__":
    unittest.main()