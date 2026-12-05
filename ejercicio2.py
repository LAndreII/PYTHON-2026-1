from abc import ABC, abstractmethod


class Investigador(ABC):
    def __init__(self, idInvestigardor, nombre):
        self.__idInvestigador = idInvestigardor
        self.__nombre = nombre

    @property
    def idInvestigador (self):
        return self.__idInvestigador
    
    @property
    def nombre(self):
        return self.__nombre
    
    @idInvestigador.setter
    def idInvestigador (self,valor):
        self.__idInvestigador = valor

    @nombre.setter
    def nombre (self,valor):
        self.__nombre = valor 
    
    @abstractmethod
    def registrarDescubrimiento(self):
        pass 
    
    def __str__(self):
        return (f" TIENE COMO INVESTIGADOR SU ID {self.__idInvestigador} "
                f" COMO NOMBRE {self.__nombre} ")


class Arqueologo (Investigador):
    def __init__(self, idInvestigardor, nombre, campamentos):
        super().__init__(idInvestigardor, nombre)
        self.__campamentos = campamentos 
        self.__culturas = []

    @property
    def campamentos(self):
        return self.__campamentos

    @property
    def culturas(self):
        return self.__culturas

    @campamentos.setter
    def campamentos (self,valor):
        self.__campamentos = valor

    def culturas (self, valor):
        if isinstance (valor, Cultura):
            self.__culturas.append(valor)
        else:
            print(" LO INGRESADO NO ES UN OBJETO CULTURA ")

    def registrarDescubrimiento(self):
        return 0 

    def __str__(self):
        return (f" TIENE COMO INVESTIGADOR SU ID {super().idInvestigador} "
                f" COMO NOMBRE {super().nombre} "
                f" COMO CAMPAMENTOS {self.__campamentos } "
                f" COMO CULTURAS {self.__culturas} ")


class Cultura:
    def __init__(self, idCultura, nombre, idAtributo, nombre1):
        self.__idCultura = idCultura
        self.__nombre = nombre
        self.__arqueologo = None
        self.__atributosCul ={
            idAtributo: AtributoCultural(idAtributo, nombre1)} 
        self.__PiezaArqueolo = []
    
    @property
    def idCultura (self):
        return self.__idCultura
    
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def arqueologo (self):
        return self.__arqueologo

    @idCultura.setter
    def idCultura (self,valor):
        self.__idCultura = valor

    @nombre.setter
    def nombre (self,valor):
        self.__nombre = valor

    def ag_arqueologo( self, valor ):
        if self.__arqueologo == None:
            if isinstance(valor, Arqueologo):
                self.__arqueologo = valor
                print("AGREGADO CON EXITO")
            else:
                print(" lo ingresado no es un arqueologo")
        else:
            print(" YA EXISTE UN ARQUEOLOGO ")

    def agr_atributos(self, valor, valor1):
        self.__atributosCul[valor] = AtributoCultural(valor,valor1)
        return (f"AGREGADO CON EXITO")
    
    def lis_atributos( self):
        ct = 0
        for clave, valor in self.__atributosCul.items():
            ct +=1
            (f"LISTANDO ATRIBUTOS CULTURALES "
             f"EL  {ct}  ATRIBUTO TIENE COMO ID {clave}"
             f" COMO NOMBRE {valor.nombre}")

    def bus_atributos(self, ID):
        return self.__atributosCul.get(ID)
    
    def eli_atributos(self, ID):
        if ID in self.__atributosCul :
            self.__atributosCul.pop(ID)
            print("SE ELIMINO CON EXITO")
        else:
            print(" NO EXISTE")

    def cant_atributos(self):
        ct = len(self.__atributosCul) 
        return (f" LA CANTIDAD DE ATRIBUTOS ES ", ct)

    def agr_Piezas (self, valor):
        if isinstance (valor, PiezaArqueologica):
            self.__PiezaArqueolo.append(valor)
            print(" SE AGREGO EXISTOSAMENTE ")
        else:
                print(" LO INGRESADO NO ES UN OBJETO CULTURA ")

    def __str__(self):
        return (f" LA CULTURA TIENE COMO ID {self.__idCultura} "
                f" TIENE COMO NOMBRE {self.__nombre} "
                f" TIENE COMO ARQUEOLOGO {self.__arqueologo} "
                f" TIENE COMO ATRIBUTOS CULTURALES {self.__atributosCul } "
                f" TIENE COMO PIEZA ARQUEOLOGICAS {self.__PiezaArqueolo } ")


class AtributoCultural:
    def __init__(self, idAtributo, nombre):
        self.__idAtributo = idAtributo
        self.__nombre = nombre
    
    @property
    def idAtributo (self):
        return self.__idAtributo
    
    @property
    def nombre(self):
        return self.__nombre
    
    @idAtributo.setter
    def idAtributo (self,valor):
        self.__idAtributo = valor

    @nombre.setter
    def nombre (self,valor):
        self.__nombre = valor

    def __str__(self):
        return (f" ATRIBUTO CULTURAL, TIENE COMO ID {self.__idAtributo} "
                f" TIENE COMO NOMBRE {self.__nombre} ")


class PiezaArqueologica:
    def __init__(self, idPieza, nombre):
        self.__idPieza = idPieza
        self.__nombre = nombre
        self.__museo = None
        self.__cultura = None

    @property
    def idPieza (self):
        return self.__idPieza
    
    @property
    def nombre(self):
        return self.__nombre

    @idPieza.setter
    def idPieza (self,valor):
        self.__idPieza = valor

    @nombre.setter
    def nombre (self,valor):
        self.__nombre = valor 

    def ag_cultura(self, valor):
        if self.__cultura == None:
            if isinstance(valor, Cultura):
                self.__cultura = valor
                print ("AGREGADO CON EXITO")
            else:
                print(" NO SE PUEDE AGREGAR NO ES UNA CULTURA") 
        else:
            print(" YA EXISTE UNA CULTURA ")

    def ag_Museo(self, valor):
        if self.__museo == None:
            if isinstance(valor, Museo):
                self.__museo = valor
                print ("AGREGADO CON EXITO")
            else:
                print(" NO SE PUEDE AGREGAR NO ES UN MUSEO") 
        else:
            print(" YA EXISTE UN MUSEO ")

    def __str__(self):
        return (f"LA PIEZA ARQUEOLOGICA TIENE COMO ID {self.__idPieza} "
                f" COMO NOMBRE {self.__nombre} "
                f" COMO MUSEO {self.__museo} "
                f" COMO CULTURAS TIENE {self.__cultura} ")
        

class Museo:
    def __init__(self, idMuseo, nombre ):
        self.__idMuseo = idMuseo
        self.__nombre = nombre
        self.__PiezasAr = {}

    @property
    def idMuseo (self):
        return self.__idMuseo
    
    @property
    def nombre(self):
        return self.__nombre
    
    @idMuseo.setter
    def idMuseo (self,valor):
        self.__idMuseo = valor

    @nombre.setter
    def nombre (self,valor):
        self.__nombre = valor

    def agr_Piezas (self, valor):
        if isinstance(valor, PiezaArqueologica):
            self.__PiezasAr[valor.idPieza] = valor
            valor.ag_Museo(self)
            print("AGREGADO CON EXITO")
        else:
            print("EL OBJETO ENVIADO NO ES PIEZA ARQUEOLOGICA")
    
    def lis_Piezas(self):
        ct = 0
        for clave, valor in self.__PiezasAr.items():
            ct +=1
            (f" PIEZA : {ct}" 
             f" CON ID {clave}  Y CON NOMBRE {valor.nombre}")

    def bus_Pieza(self, id):
        return self.__PiezasAr.get(id)

    def elim_Pieza(self, id):
        if id in self.__PiezasAr:
            print("EXISTE")
            self.__PiezasAr.pop(id)
            print("SE ELIMINO")
        else:
            print(" NO EXISTE")
    
    def cant_Piezas(self):
        ct = len(self.__PiezasAr)
        return(f" LA CANTIDAD DE PIEZAS SON TAL", ct)
    
    def __str__(self):
        return (f" EL MUSEO TIENE COMO ID {self.__idMuseo} "
                f" COMO NOMBRE TIENE {self.__nombre} "
                f" COMO PIEZA ARQUEOLOGICA {self.__PiezasAr} ")
    

if __name__ == "__main__":
    print("=== 1. CREANDO OBJETOS ===")

    arq1 = Arqueologo("INV-001", "Julio C. Tello", 10)
    cult1 = Cultura("CUL-001", "Paracas", "ATR-01", "Mantos Textiles")
    pieza1 = PiezaArqueologica("PZA-001", "Fardo Funerario")
    museo1 = Museo("MUS-001", "Museo Nacional de Arqueología")
    print("Objetos creados correctamente.\n")

    print("=== 2. PROBANDO RELACIÓN: ARQUEÓLOGO - CULTURA ===")

    cult1.ag_arqueologo(arq1)
    print(f"¿Quién descubrió la cultura {cult1.nombre}? -> {cult1.arqueologo.nombre}\n")

    print("=== 3. PROBANDO RELACIÓN: CULTURA - PIEZA ===")

    cult1.agr_Piezas(pieza1)
    pieza1.ag_cultura(cult1)
    print(f"Piezas en la cultura {cult1.nombre}:")

    print(cult1) 
    print()

    print("=== 4. PROBANDO RELACIÓN: MUSEO - PIEZA ===")

    museo1.agr_Piezas(pieza1)
    pieza1.ag_Museo(museo1)
    
    print("Datos del Museo:")
    print(museo1) 
    
    print("\nDatos de la Pieza:")
    print(pieza1) 