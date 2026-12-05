

class RedSocial:
    def __init__(self, idRed, nombre):
        self.__idRed = idRed
        self.__nombre = nombre
        self.__publicaciones = {}
        self.__moderador = None 
        self.__grupo = None 
    
    @property
    def idred (self):
        return self.__idRed
    
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def publicaciones (self):
        return self.__publicaciones
    
    @property
    def moderador(self):
        return self.__moderador
    
    @property
    def grupo(self):
        return self.__grupo
    
    @nombre.setter
    def nombre (self, valor):
        self.__nombre = valor

    @idred.setter
    def idred(self, valor):
        self.__idRed = valor
    
    def ag_publicaciones (self, valor, valor1, valor2, valor3 ):
        self.__publicaciones[valor] = Publicacion(valor, valor1, valor2,valor3)

    def listar_publicaciones(self):
        for clave, Valor in self.__publicaciones.items():
            print(" LA PUBLICACION CON CLAVE TAL {clave}")
            print(" TIENE COMO CONTENIDO{self.__publicaciones.contenido}")
            print(" TIENE COMO ID DE AUTOR {self.__publicaciones.autor.idusuario}")
            print(" TIENE COMO NOMBRE DE AUTOR {self.__publicaciones.autor.nombre}")

    def buscar_publicaciones(self, ID):
        return self.__publicaciones.get(ID)

    def eliminar_publicaciones(self, ID):
            if ID in self.__publicaciones:
                self.__publicaciones.pop(ID)
                print(" BORRADO CON EXISTO")
            else:
                print(" NO EXISTE")

    def ag_moderador(self, valor, valor1):
        if  self.__moderador == None:
                self.__moderador = Moderador(valor, valor1)
        else: 
            print("YA EXISTE UN MODERADOR")
    
    def ag_grupo(self, valor, valor1):
        if  self.__grupo == None:
                self.__grupo = Grupo(valor, valor1)
        else: 
            print("YA EXISTE UN GRUPO")

    def __str__(self):
        return (f"EL ID DE LA RED ES {self.__idRed}\n"
                f"EL NOMBRE DE LA RED ES  {self.__nombre}\n"
                f"LAS PUBLICACIONES SON  {self.__publicaciones}\n"
                f"EL MODERADOR ES  {self.__moderador}\n"
                f"EL GRUPO ES  {self.__grupo}\n"
                )




class Publicacion:
    def __init__(self, idPublicacion, contenido, idUsuario, nombre):
        self.__idPublicacion = idPublicacion
        self.__contenido = contenido
        self.__autor = Usuario (idUsuario, nombre)

    @property
    def idPublicacion(self):
        return self.__idPublicacion
    
    @property
    def contenido(self):
        return self.__contenido

    @property
    def autor(self):
        return self.__autor
    
    @idPublicacion.setter
    def idPublicacion (self, valor):
        self.__idPublicacion = valor

    @contenido.setter
    def contenido (self, valor):
        self.__contenido = valor

    @autor.setter
    def autor(self, valor,valor1):
        self.__autor = Usuario(valor,valor1)

    def __str__(self):
        return (f"EL ID DE LA PUBLICACION ES {self.__idPublicacion}\n"
                f"EL NOMBRE DEL AUTOR ES  {self.__autor}\n"
                f"EL CONTENIDO ES  {self.__contenido}\n"
                f"EL MODERADOR ES  \n"
                )



class Moderador:
    def __init__(self, idModerador, nombre):
        self.__idModerador = idModerador
        self.__nombre  = nombre
    
    @property
    def idModerador(self):
        return self.__idModerador

    @property
    def nombre(self):
        return self.__nombre

    @idModerador.setter
    def idModerador (self, valor):
        self.__idModerador = valor

    @nombre.setter
    def nombre (self, valor):
        self.__nombre = valor

    def __str__(self):
        return (f"EL ID DEL MODERADOR ES {self.__idModerador}\n"
                f"EL NOMBRE DEL MODERADOR ES  {self.__nombre}\n"
                )

class Grupo:
    def __init__(self, idGrupo, fechaCreacion):
        self.__idGrupo = idGrupo
        self.__fechaCreacion = fechaCreacion
        self.__miembros = {}

    @property
    def idGrupo(self):
        return self.__idGrupo
    
    @property
    def fechaCreacion(self):
        return self.__fechaCreacion
    
    @idGrupo.setter
    def idGrupo (self, valor):
        self.__idGrupo = valor

    @fechaCreacion.setter
    def fechaCreacion(self, valor):
        self.__fechaCreacion = valor
    
    def ag_miembros (self, valor, valor1):
        self.__miembros[valor] = Usuario(valor,valor1)

    def listar_miembros(self):
        for clave, Valor in self.__miembros.items():
            print(" MIEMBRO CON CLAVE TAL {clave}")
            print(" MIEMBRO COMO NOMBRE  {valor.nombre}")

    def buscar_miembros(self, ID):
        return self.__miembros.get(ID)

    def eliminar_miembros(self, ID):
            if ID in self.__miembros:
                self.__miembros.pop(ID)
                print(" BORRADO CON EXISTO")
            else:
                print(" NO EXISTE")

    def __str__(self):
        return (f"EL ID DEL GRUPO ES {self.__idGrupo}\n"
                f"LA FECHA DE CREACION ES  {self.__fechaCreacion}\n"
                f"LOS MIEMBROS SON  {self.__miembros}\n"
                )
    


class Usuario:
    def __init__(self, idUsuario, nombre):
        self.__idUsuario = idUsuario
        self.__nombre = nombre

    @property
    def idUsuario(self):
        return self.__idUsuario

    @property
    def nombre(self):
        return self.__nombre

    @idUsuario.setter
    def idUsuario (self, valor):
        self.__idUsuario = valor

    @nombre.setter
    def nombre (self, valor):
        self.__nombre = valor

    def __str__(self):
        return (f"EL NOMBRE DEL USUARIO ES {self.__nombre}\n")


red = RedSocial(989, "facebook")
Mod = red.ag_moderador(900 ,  "PEPE")
g1 = red.ag_grupo(899, "OSITOS")
red.grupo.ag_miembros( 199, "ANA")
red.grupo.ag_miembros( 900, "DOKI")
red.grupo.ag_miembros(122,  "JUANA")
red.ag_publicaciones(123, "comic", 782, "juano")
red.ag_publicaciones(124, "comic", 722, "juacito")
red.ag_publicaciones(125, "comic", 781, "bro")
print(red)