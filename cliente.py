# punto 2

class Cliente:

    def __init__(self, numero_id, nombres, apellidos, email):
        self.__numero_id = numero_id
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__email = email

    def establecer_numero_id(self, numero_id):
        self.__numero_id = numero_id

    def establecer_nombres(self, nombres):
        self.__nombres = nombres

    def establecer_apellidos(self, apellidos):
        self.__apellidos = apellidos

    def establecer_email(self, email):
        self.__email = email

    def obtener_numero_id(self):
        return self.__numero_id

    def obtener_nombres(self):
        return self.__nombres

    def obtener_apellidos(self):
        return self.__apellidos

    def obtener_email(self):
        return self.__email
    
    # punto 5
    def __eq__(self, other):
        if not isinstance(other, Cliente):
            return False
        return self.__numero_id == other.__numero_id

    def __str__(self):
        return (f"Cliente(id={self.__numero_id}, "
                f"nombres='{self.__nombres}', "
                f"apellidos='{self.__apellidos}', "
                f"email='{self.__email}')")
