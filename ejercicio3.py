from abc import ABC, abstractmethod

class EstacionControl:
    def __init__(self, codigo, nombre):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__unidadAutonoma = {}
    
    @property
    def codigo(self):
        return self.__codigo
    
    @property
    def nombre (self):
        return self.__nombre
    
    @property
    def unidadAutonoma (self):
        return self.__unidadAutonoma
    
    @codigo.setter
    def codigo(self, valor):
        self.__codigo = valor

    @nombre.setter 
    def nombre(self, valor):
        self.__nombre = valor
    
    def agr_unidades (self, valor):
        if isinstance(valor, UnidadAutonoma):
            self.__unidadAutonoma[valor.idUnidad] = valor

    def lis_unidades (self):
        ct=0
        for clave, valor in self.__unidadAutonoma.items():
            ct += 1
            (f" UNIDAD AUTONOMA: {ct} "
            f" TIENE COMO ID {valor.idUnidad} ")
            if isinstance(valor, AutoAutonomo):
                print(" ES UN AUTO AUTONOMO ")
                print(" EL NIVEL DE BATERIA ES {valor.nivelBateria}")
                print(" {valor.sensor} ")
            elif isinstance(valor, DroneMensajero):
                print(" ES UN DRONE MENSAJERO ")
                print(" TIENE COMO PROPULSOR {valor.propulsores} ")
            elif isinstance(valor, RobotAsistente):
                print(" ES UN ROBOT ASISTENTE ")
                print(" TIENE COMO CAPACIDAD DE CARGA {valor.capacidadCargar} ")

    def bus_unidades(self, ID):
        return self.__unidadAutonoma.get(ID)
    
    def elim_unidades(self, ID):
        if ID in self.__unidadAutonoma:
            self.__unidadAutonoma.pop(ID)
            print(" ELIMINNACION CON EXITO")
        else:
            print(" NO EXISTE ESA UNIDAD ")

    def cant_unidades(self):
        l = len(self.__unidadAutonoma)
        return l 
    
    def calCapacidad(self):
        c = 0  
        for valor in self.__unidadAutonoma.values():
            if isinstance (valor, AutoAutonomo):
                if 0 < valor.nivelBateria < 100 :
                    if 100 < valor.sensor.resolucion <1000:
                        c += valor.desempenio
            elif isinstance (valor, DroneMensajero):
                if 2 < valor.propulsor < 8:
                    c+= valor.desempenio
            elif isinstance (valor, RobotAsistente):
                if 5 < valor.capacidadCargar < 50:
                    c+= valor.desempenio        
        return (f" LA CAPACIDAD DE CARGA ES {c} ")

    def __str__(self):
        u = self.lis_unidades()
        return (f" ESTACION DE CONTROL CON CODIGO { self.__codigo}"
                f" CON NOMBRE {self.__nombre} "
                f" LISTA DE UNIDADES: \n {u} ")
    

class UnidadAutonoma(ABC):
    def __init__(self, idUnidad):
        self.__idUnidad =idUnidad
    
    @property
    def idUnidad(self):
        return self.__idUnidad

    @idUnidad.setter
    def idUnidad(self, valor):
        self.__idUnidad = valor
    
    @abstractmethod
    def iniciar (self):
        pass 

    @abstractmethod
    def detener(self):
        pass

    @abstractmethod
    def desempenio (self):
        pass


class AutoAutonomo(UnidadAutonoma):
    def __init__(self, idUnidad, nivelBateria):
        super().__init__(idUnidad)
        self.__nivelBateria = nivelBateria
        self.__sensor = None

    @property
    def nivelBateria (self):
        return self.__nivelBateria
    
    @property
    def sensor (self):
        return self.__sensor
    
    @nivelBateria.setter
    def nivelBateria (self, valor):
        self.__idUnidad = valor
    
    def ag_sensor (self, valor, valor1):
        if self.__sensor == None:
            self.__sensor = SensorLidar(valor, valor1)
            print(" AGREGADO CON EXISTO ")
        else:
            print(" YA EXISTE UN SENSOR")
    
    def iniciar(self):
        return(f" SISTEMA DE NAVEGACION ACTIVADO")
    
    def detener(self):
        return (f" VEHICULO ESTACIONADO ")
    
    def desempenio(self):
        if self.__sensor == None:
            return (f" AUN NO EXISTE UN SENSOR NO SE PUEDE CALCULAR")
        else:
            return self.__nivelBateria * (self.__sensor.resolucion/100)
    
    def __str__(self):
        return (f" EL AUTO AUTONOMO TIENE COMO ID {self.__idUnidad} "
                f" COMO NIVEL DE BATERIA {self.__nivelBateria} "
                f" COMO SENSOR TIENE {self.__sensor} ")
    

class SensorLidar:
    def __init__(self, resolucion, rangoMetros):
        self.__resolucion = resolucion
        self.__rangoMetros = rangoMetros

    @property 
    def resolucion (self):
        return self.__resolucion
    
    @property
    def rangoMetros(self):
        return self.__rangoMetros
    
    @resolucion.setter
    def resolucion(self, valor):
        self.__resolucion = valor
    
    @rangoMetros.setter
    def rangoMetros(self, valor):
        self.__rangoMetros = valor
    
    def __str__(self):
        return (f" RESOLUCION {self.__resolucion} "
                f" RANGO METROS { self.__rangoMetros} ")


class DroneMensajero(UnidadAutonoma):
    def __init__(self, idUnidad, propulsor):
        super().__init__(idUnidad)
        self.__propulsor = propulsor

    @property
    def propulsor (self):
        return self.__propulsor
    
    @propulsor.setter
    def propulsor (self, valor):
        self.__propulsor = valor

    def iniciar(self):
        return (f" PROPULSORES ENCENDIDOS")
    
    def detener(self):
        return (f" ATERRIZAJE COMPLETADO ")
    
    def desempenio(self):
        return self.__propulsor*10
    
    def __str__(self):
        return (f" DRONE MENSAJERO TIENE COMO ID {self.__idUnidad}"
                f" COMO PROPULSOR {self.__propulsor} ")

   
class RobotAsistente(UnidadAutonoma):
    def __init__(self, idUnidad, capacidadCargar):
        super().__init__(idUnidad)
        self.__capacidadCargar = capacidadCargar
    
    @property
    def capacidadCargar (self):
        return self.__capacidadCargar
    
    @capacidadCargar.setter
    def capacidadCargar (self, valor):
        self.__capacidadCargar = valor

    def iniciar(self):
        return (f" RUTINA PRINCIPAL INICIADA")
    
    def detener(self):
        return (f" RUTINA DETENIDA ")
    
    def desempenio(self):
        return self.__capacidadCargar*2
    
    def __str__(self):
        return (f" DRONE MENSAJERO TIENE COMO ID {self.__idUnidad}"
                f" COMO PROPULSOR {self.__capacidadCargar} ")