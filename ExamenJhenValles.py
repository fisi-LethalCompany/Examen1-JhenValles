class Pasajero:
    def __init__(self, dni, nombre_completo, edad, peso_equipaje, ruta):
        self.dni = dni
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.peso_equipaje = peso_equipaje
        self.ruta = ruta

    @property
    def dni(self):
        return self.__dni
    
    @dni.setter
    def dni(self, valor):
        if not isinstance(valor, str) or len(valor) != 8 or not valor.isdigit():
            raise ValueError("El DNI debe ser una cadena de exactamente 8 dígitos numéricos.")
        self.__dni = valor

    @property
    def nombre_completo(self):
        return self.__nombre_completo
    
    @nombre_completo.setter
    def nombre_completo(self, valor):
        if not isinstance(valor, str):
            raise ValueError("El nombre completo debe ser una cadena de texto.")
        
        # Elimina espacios sobrantes
        valor_limpio = valor.strip() 
        
        if len(valor_limpio) < 5:
            raise ValueError("El nombre completo debe tener al menos 5 caracteres.")
            
        # Guarda con la primera letra de cada palabra en mayúscula
        self.__nombre_completo = valor_limpio.title()

    @property
    def edad(self):
        return self.__edad
    
    @edad.setter
    def edad(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ValueError("La edad debe ser un número entero.")
        if not (0 <= valor <= 120):
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        self.__edad = valor

    @property
    def peso_equipaje(self):
        return self.__peso_equipaje

    @peso_equipaje.setter
    def peso_equipaje(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise ValueError("El peso del equipaje debe ser un número (float).")
        if not (0 <= valor <= 25):
            raise ValueError("El peso del equipaje debe estar entre 0 y 25 kg.")
        self.__peso_equipaje = float(valor)

    @property
    def ruta(self):
        return self.__ruta

    @ruta.setter
    def ruta(self, valor):
        rutas_permitidas = ["Iquitos-Nauta", "Iquitos-Yurimaguas", "Iquitos-Pucallpa", "Iquitos-Sta. Rosa"]
        if valor not in rutas_permitidas:
            raise ValueError(f"Ruta no permitida. Opciones válidas: {', '.join(rutas_permitidas)}.")
        self.__ruta = valor

    ################ LECTURA ###############

    @property
    def categoria_edad(self):
        if self.edad < 12:
            return "Niño"
        elif 12 <= self.edad <= 17:
            return "Adolescente"
        elif 18 <= self.edad <= 59:
            return "Adulto"
        else:
            return "Adulto mayor"
        
    @property
    def tarifa_base(self):
        tarifas = {
            "Iquitos-Nauta": 25.0,
            "Iquitos-Sta. Rosa": 80.0,
            "Iquitos-Yurimaguas": 120.0,
            "Iquitos-Pucallpa": 180.0
        }
        return tarifas[self.ruta]
    
    @property
    def recargo_equipaje(self):
        if self.peso_equipaje <= 15:
            return 0.0
        exceso = self.peso_equipaje - 15
        return exceso * 2.0
    
    @property
    def tarifa_total(self):
        base = self.tarifa_base
        if self.categoria_edad in ["Niño", "Adulto mayor"]:
            # Descuento del 50% solo sobre la tarifa base
            base *= 0.5 
        return base + self.recargo_equipaje
    

    ################ MÉTODOS ADICIONALES ###############

    #__str__(self): retorna una boleta legible con todos los datos del pasajero, su categoria y el desglose de su tarifa total
    def __str__(self):
        # Retorna una boleta legible con el desglose
        return (
            f"\n{'='*40}\n"
            f"      BOLETA DE PASAJERO FLUVIAL\n"
            f"{'='*40}\n"
            f" Pasajero  : {self.nombre_completo}\n"
            f" DNI       : {self.dni}\n"
            f" Edad      : {self.edad} años ({self.categoria_edad})\n"
            f" Ruta      : {self.ruta}\n"
            f" Equipaje  : {self.peso_equipaje:.2f} kg\n"
            f"{'-'*40}\n"
            f" Tarifa Base       : S/. {self.tarifa_base:.2f}\n"
            f" Descuento Base    : S/. {self.tarifa_base - (self.tarifa_total - self.recargo_equipaje):.2f}\n"
            f" Recargo Equipaje  : S/. {self.recargo_equipaje:.2f}\n"
            f" TARIFA TOTAL      : S/. {self.tarifa_total:.2f}\n"
            f"{'='*40}\n"
        )
    

################ PRUEBAS OBLIGATORIAS ###############

if __name__ == "__main__":
    print("Iniciando pruebas del sistema\n")

    #1. Prueba exitosa (Adulto sin recargo de equipaje)
    try:
        p1 = Pasajero(
            dni="76543210", 
            nombre_completo="  carlos mendoza  ", 
            edad=35, 
            peso_equipaje=12, 
            ruta="Iquitos-Pucallpa"
        )
        print("Pasajero 1 creado con éxito:")
        print(p1)
    except ValueError as e:
        print(f"Error al crear pasajero 1: {e}")

    #2. Prueba exitosa (Adulto mayor con descuento y recargo de equipaje)
    try:
        p2 = Pasajero(
            dni="12345678", 
            nombre_completo="maria luisa rojas", 
            edad=65, 
            peso_equipaje=20.5, 
            ruta="Iquitos-Nauta"
        )
        print("Pasajero 2 creado con éxito:")
        print(p2)
    except ValueError as e:
        print(f"Error al crear pasajero 2: {e}")

    #3. Prueba de fallo (DNI inválido)
    print("\n======== Prueba de validación de error ========")
    try:
        p_error1 = Pasajero("123A5678", "Juan Perez", 30, 10, "Iquitos-Nauta")
    except ValueError as e:
        print(f"Validación de DNI exitosa -> {e}")

    #4. Preba de fallo (Peso de equipaje excedido)
    try:
        p_error2 = Pasajero("87654321", "Ana Gomez", 25, 30.5, "Iquitos-Yurimaguas")
    except ValueError as e:
        print(f"Validación de Equipaje exitosa -> {e}")

    #5. Prueba de fallo (Ruta inválida)
    try:
        p_error3 = Pasajero("11223344", "Luis Rios", 22, 10, "Iquitos-Lima")
    except ValueError as e:
        print(f"Validación de Ruta exitosa -> {e}")