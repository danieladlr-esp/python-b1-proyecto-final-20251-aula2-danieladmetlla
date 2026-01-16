"""
Ejercicio 1: Sistema de comida rápida
 
Implementar un paquete llamado ‘products' que tiene dos módulos: ‘food_package.py' y ‘product.py', con la siguiente estructura:

products/
        __init__.py
        food_package.py
        product.py

El módulo food_package.py contendrá una clase abstracta denominada 'FoodPackage' con dos funciones abstractas: 'def pack(self)  -> str ' y 'def material(self) -> str '. Esta clase nos permite crear un tipo específico de paquete o envoltura dependiendo del tipo de alimento a empacar, por ejemplo:

Un vaso de soda puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Una hamburguesa puede ser empacada en un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las siguientes clases ‘Wrapping’, ‘Bottle’, ‘Glass’ y ‘Box’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Wrapping’ se puede definir como:

class Wrapping(FoodPackage):  
  def pack(self):
    return "Food Wrap Paper"
  def material(self):
    return "Aluminium" 

El módulo 'product.py’ contendrá una clase abstracta denominada 'Product' con dos funciones abstractas: 'def type(self) -> str' y 'def foodPackage(self)-> FoodPackage. Esta clase nos permita crear un producto específico y relacionarlo con su tipo de empaque por ejemplo:

Un producto con código de barras G1, es una soda Sprite cuyo precio es de 5 euros, pertenece al tipo Soda y puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Un producto con código de barras H1, es una hamburguesa Bacon  cuyo precio es de 15 euros, pertenece al tipo Hamburger y puede ser empacado en un paquete un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Hamburger’, ‘Soda’, ‘Drink’ y ‘HappyMeal’, es decir, de forma parecida al módulo anterior, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Hamburger’, se puede definir como:

class Hamburger(Product):
    def __init__(self, id:str, name:str, price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburger"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
Implementar un paquete llamado ‘users' que tiene un módulo ‘user.py', con la siguiente estructura:

users/
        __init__.py
        user.py

El módulo 'user.py' contendrá una clase abstracta denominada ‘User’ que tiene un constructor por defecto para los siguientes datos 'def __init__(self, dni:str, name:str, age:int) ', con una función abstracta: 'def describe(self) '.

Luego en el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Cashier’ y ‘Customer’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Adicionalmente, estas clases se diferencian por los parámetros que reciben sus constructores, por tanto, debemos hacer uso de herencia para inicializar el constructor de la clase padre y agregar características propias a cada clase.  

Implementar un paquete llamado 'util' que tiene dos módulos, denominados 'file_manager.py' y 'converter.py’, con la siguiente estructura:

util/
        __init__.py
        file_manager.py
        converter.py

El módulo ‘file_manager.py' contendrá una clase ‘CSVFileManager’ la cual es una implementaciòn libre y debe incluir las funciones:

La función 'def read(self)' lee un archivo en formato CSV y permite exportar su resultado como un Data Frame.
La función 'def write(self, dataFrame)' convierte un Data Frame en un archivo CSV. Esta es una función opcional, se deja al estudiante la implementación.

Los archivos en formato CSV se encuentran en la ruta “data/”, a continuación, se describe el contenido de cada archivo:

cashiers.csv: Información de los cajeros que harán uso del sistema.
customers.csv: Información de los clientes que harán uso del sistema.
drinks.csv: Información de los diferentes tipos de bebidas.
sodas.csv: Información de los diferentes tipos de gaseosas.
hamburgers.csv: Información de los diferentes tipos de hamburguesas.
happyMeal.csv: Información de los diferentes tipos de happy meals.

El módulo 'converter.py' contendrá una clase denominada ‘Converter’ con una función abstracta para convertir las filas de un Data Frame en instancias de objetos. La función sería ‘def convert(self, dataFrame, *args) -> list’. Adicionalmente esta clase debe incluir un método que permite imprimir la información de los objetos ‘def print(self, list)’. En el mismo módulo se deberán incluir las implementaciones específicas que permitan leer los archivos en formato CSV y convertir sus filas en objetos de cada clase utilizando los paquetes product y users.

Implementar un paquete llamado 'orders' que tiene un módulo 'order.py', con la siguiente estructura:

orders/
        __init__.py
        order.py

El módulo 'order.py' contendrá una clase denominada ‘Order’ con un constructor ‘def __init__(self, cashier:Cashier, customer:Customer):’, el cual permite inicializar la clase con los datos del cajero, del cliente y la lista de productos vacía por defecto. Además, debe incluir tres funciones para agregar productos, calcular el total de la orden solicitada y mostrar la información de la orden que está siendo procesada. Las funciones son ‘def add(self, product: Product)', ' def calculateTotal(self) -> float' y ‘def show(self)’, respectivamente.

Finalmente tendremos una clase principal que se llamará ‘PrepareOrder’ en la cual se deberá realizar una implementación que permita integrar los diferentes módulos empleados para leer los archivos en formato CSV y convertirlos en objetos. La implementación de esta clase es libre, es decir, no indicaremos las funciones que debe contener, pero la funcionalidad de la clase debe permitir crear una opción de menú que permita buscar los clientes, los cajeros y los productos para finalmente crear una orden. 

Se sugiere utilizar los métodos de entrada de teclado para leer los datos del dni cajero, cliente e id de los productos. 


A grandes rasgos, la aplicación seguiría los siguientes pasos:

1)	Leer archivos en formato csv: 
a.	Leer cada archivo en formato csv: Utilizar una instancia de la clase 'CSVFileManager' y llamar al método 'read()'.
2)	Convertir a listas de objetos:
a.	Convertir cajeros: Función creada por el alumno  
b.	Convertir clientes: Función creada por el alumno 
c.	Convertir productos: Función creada por el alumno 
3)	Preparar Orden:
a.	Buscar cajero por dni: Función creada por el alumno y debe devolver una instancia de tipo cajero.
b.	Buscar cliente por dni. Función creada por el alumno y debe devolver una instancia de tipo cliente.
c.	Inicializar Orden: Utilizar una instancia la clase 'Order', e inicializar con su constructor por defecto.
d.	Mostrar productos a vender: Función creada por el alumno.
e.	Escoger productos: Función creada por el alumno.
f.	Agregar productos: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'add()'.
4)	Mostrar Orden: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'show()'


"""
from users import *
from util.file_manager import CSVFileManager
from util.converter import CashierConverter, CustomerConverter, ProductConverter
from orders.order import Order
from products.product import Product

class PrepareOrder:
 #Write your code here

 def _init_(self):
  self.cashiers = []
  self.customer = []
  self.products = []
  self.cashier_df = None
  self.product_dfs = {}

def load_csv_files(self):
    """PASO 1: Leer archivos en formato CSV"""
    print("="*50)
    print("PASO 1: LEYENDO ARCHIVOS CSV")
    print("="*50)

    base_path = "data\"

    # 1a. Leer cada archivo CSV usando CSVFileManager
    try:
     # Cajeros
     cashier_manager = CSVFileManager(base_path + "cashier.csv")
     self.cashier_df = cashier_manager.read()
     print(f"cashier.csv cargado: {len(self.cashier_df)} registros")
     # Clientes
     customer_manager = CSVFileManager(base_path + "customers.csv")
     self.customer_df = customer_manager.read()
     print(f"customer.csv cargado: {len(self.customer_df)} registros")
     # Productos
     product_files = {
      "hamburgers": "hamburgers.csv",
      "sodas": "sodas.csv",
      "drinks": "drinks.csv",
      "happyMeal": "happyMeal.csv"
     }

     for product_type, file_name in product_files.items():
      manager = CSVFilemanager(base-path + file_name)
      df = manager.read()
      self.product_dfs[product_type] = df
       print(f"{file_name} cargado: {len(df)} registros")

    except Exception as e:
     print(f"Error al cargar archivos CSv: {e}")
     raise

def convert_to_objects(self):
 print("\n" + "="*50)
 print("Paso 2: Convirtiendo a objetos")
 print("="*50)

# 2a. Convertir cajeros 
def convert_cashiers(df):
 converter = CashierConverter()
 cashiers = converter.convert(df)
 print(f"Cajeros convertidos: {len(cashiers)}")

# 2b. Convertir clientes
def convert_customers(df):
 converter = CustomerConverter()
 customers = converter.convert(df)
 print(f"Clientes convertidos: {len(customers)}")
 return customers

# 2c. Convertir productos
def convert_all_products(product_dfs):
 all_products = []
 for product_type, df in product_dfs.items():
  converter = ProductConverter(product_type)
  products = converter.convert(df)
  all_products.extend(products)
  print(f" {product_type} convertidos: {len(product)}")

return all_products

# Ejecutar conversiones
self.cashiers = convert_cashiers(self.cashier_df)
self.customers = convert_customers(self.customer_df)
self.products = convert_all_products(self.product_dfs)
        
 print(f"\n Total objetos cargados:")
 print(f"  - Cajeros: {len(self.cashiers)}")
 print(f"  - Clientes: {len(self.customers)}")
 print(f"  - Productos: {len(self.products)}")

def find_cashier_by_dni(self, dni):
    """PASO 3a: Buscar cajero por DNI - Función creada por el alumno"""
    for cashier in self.cashiers:
        if cashier.dni == dni:
            return cashier
        return None
    
    def find_customer_by_dni(self, dni):
        """PASO 3b: Buscar cliente por DNI - Función creada por el alumno"""
        for customer in self.customers:
            if customer.dni == dni:
                return customer
        return None
    
    def display_products(self):
        """PASO 3d: Mostrar productos a vender - Función creada por el alumno"""
        print("\n" + "="*60)
        print("PRODUCTOS DISPONIBLES PARA LA VENTA")
        print("="*60)

        # Agrupar productos por tipo para mejor visualización
        products_by_type = {}
        for product in self.products:
            product_type = product.type()
            if product_type not in products_by_type:
                products_by_type[product_type] = []
            products_by_type[product_type].append(product)
        
        # Mostrar productos por categoría
        for product_type, products in products_by_type.items():
            print(f"\n{product_type.upper()}:")
            print("-" * 40)
            for product in products:
                package = product.foodPackage()
                print(f"  ID: {product.id} | {product.name:<20} | ${product.price:>6.2f}")
                print(f"       Empaque: {package.pack()} - Material: {package.material()}")

def select_products(self):
        """PASO 3e: Escoger productos - Función creada por el alumno"""
        selected_products = []
        
        while True:
            # Mostrar productos disponibles
            self.display_products()
            
            # Pedir ID del producto
            product_id = input("\nIngrese el ID del producto que desea agregar (o 'fin' para terminar): ").strip()
            
            if product_id.lower() == 'fin':
                if len(selected_products) == 0:
                    print("Debe agregar al menos un producto a la orden.")
                    continue
                break
            
            # Buscar producto por ID
            product_found = None
            for product in self.products:
                if product.id.lower() == product_id.lower():
                    product_found = product
                    break
            
            if product_found:
                selected_products.append(product_found)
                total_parcial = sum(p.price for p in selected_products)
                print(f"✓ Agregado: {product_found.name} (${product_found.price:.2f})")
                print(f"  Total parcial: ${total_parcial:.2f}")
                
                # Preguntar si desea agregar otro producto
                if len(selected_products) > 0:
                    continuar = input("¿Desea agregar otro producto? (si/no): ").lower()
                    if continuar != 'si':
                        break
            else:
                print(f"✗ No se encontró ningún producto con ID: {product_id}")
                print("Intente nuevamente o ingrese 'fin' para terminar.")
        
        return selected_products
    
    def prepare_order_flow(self):
        """Flujo completo para preparar una orden siguiendo los pasos 3 y 4"""
        
        print("\n" + "="*60)
        print("PREPARACIÓN DE NUEVA ORDEN")
        print("="*60)
        
        # PASO 3a: Buscar cajero por DNI
        cashier = None
        while cashier is None:
            dni_cajero = input("\nIngrese DNI del cajero: ").strip()
            cashier = self.find_cashier_by_dni(dni_cajero)
            if cashier:
                print(f"✓ Cajero encontrado: {cashier.name}")
            else:
                print("✗ Cajero no encontrado. Intente nuevamente.")
        
        # PASO 3b: Buscar cliente por DNI
        customer = None
        while customer is None:
            dni_cliente = input("Ingrese DNI del cliente: ").strip()
            customer = self.find_customer_by_dni(dni_cliente)
            if customer:
                print(f"✓ Cliente encontrado: {customer.name}")
            else:
                print("✗ Cliente no encontrado. Intente nuevamente.")
        
        # PASO 3c: Inicializar Orden
        order = Order(cashier, customer)
        print("\n✓ Orden inicializada correctamente")
        
        # PASO 3d y 3e: Mostrar y seleccionar productos
        print("\nSelección de productos:")
        selected_products = self.select_products()
        
        # PASO 3f: Agregar productos a la orden
        for product in selected_products:
            order.add(product)
        
        print(f"\n✓ {len(selected_products)} productos agregados a la orden")

# PASO 4: Mostrar Orden
        print("\n" + "="*60)
        print("RESUMEN DE LA ORDEN")
        print("="*60)
        order.show()
        
        # Opcional: Guardar orden
        self.save_order_option(order)
        
        return order
    
    def save_order_option(self, order):
        """Opcional: Guardar la orden en archivo CSV"""
        save = input("\n¿Desea guardar esta orden en archivo CSV? (si/no): ").lower()
        
        if save == 'si':
            try:
                import pandas as pd
                import datetime
                import os
                
                # Crear directorio data si no existe
                if not os.path.exists("data"):
                    os.makedirs("data")
                
                # Preparar datos de la orden
                order_data = {
                    'cashier_dni': order.cashier.dni,
                    'cashier_name': order.cashier.name,
                    'customer_dni': order.customer.dni,
                    'customer_name': order.customer.name,
                    'date': datetime.datetime.now().strftime("%Y-%m-%d"),
                    'time': datetime.datetime.now().strftime("%H:%M:%S"),
                    'total': order.calculateTotal(),
                    'num_products': len(order.products)
                }
                
                # Agregar información de productos
                for i, product in enumerate(order.products, 1):
                    order_data[f'product_{i}_id'] = product.id
                    order_data[f'product_{i}_name'] = product.name
                    order_data[f'product_{i}_price'] = product.price
                
                df = pd.DataFrame([order_data])
                
                # Guardar en archivo
                file_path = "data/orders_history.csv"
                manager = CSVFileManager(file_path)
                
                # Si el archivo ya existe, agregar al final
                try:
                    existing_df = manager.read()
                    if not existing_df.empty:
                        df = pd.concat([existing_df, df], ignore_index=True)
                except:
                    pass  # Si no existe, se crea nuevo
                
                manager.write(df)
                print(f"✓ Orden guardada en: {file_path}")
                
            except Exception as e:
                print(f"✗ Error al guardar la orden: {e}")
    
    def run(self):
        """Método principal para ejecutar el sistema"""
        print("="*60)
        print("SISTEMA DE GESTIÓN DE COMIDA RÁPIDA")
        print("="*60)
        
        # Cargar y preparar datos
        try:
            # PASO 1: Leer archivos CSV
            self.load_csv_files()
            
            # PASO 2: Convertir a objetos
            self.convert_to_objects()
            
            # Menú principal
            while True:
                print("\n" + "="*50)
                print("MENÚ PRINCIPAL")
                print("="*50)
                print("1. Crear nueva orden")
                print("2. Ver cajeros disponibles")
                print("3. Ver clientes registrados")
                print("4. Ver productos disponibles")
                print("5. Salir")
                
                opcion = input("\nSeleccione una opción (1-5): ").strip()
                
                if opcion == "1":
                    # PASO 3 y 4: Preparar y mostrar orden
                    self.prepare_order_flow()
                
                elif opcion == "2":
                    print("\nCAJEROS DISPONIBLES:")
                    print("-" * 40)
                    for cashier in self.cashiers:
                        print(cashier.describe())
                
                elif opcion == "3":
                    print("\nCLIENTES REGISTRADOS:")
                    print("-" * 40)
                    for customer in self.customers:
                        print(customer.describe())
                
                elif opcion == "4":
                    self.display_products()
                
                elif opcion == "5":
                    print("\n¡Gracias por usar el sistema!")
                    break
                
                else:
                    print("Opción no válida. Intente nuevamente.")
                
                input("\nPresione Enter para continuar...")
                
        except Exception as e:
            print(f"\n✗ Error en el sistema: {e}")
            print("Por favor, verifique que los archivos CSV estén en la carpeta 'data/'")

# Si se ejecuta directamente, iniciar el sistema
if __name__ == "__main__":
    preparador = PrepareOrder()
    preparador.run()
     


    


