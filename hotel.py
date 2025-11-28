from reserva import Reserva

class Hotel:
    def __init__(self):
        self.__quartos = []
        self.__hospedes = []
        self.__reservas = []

    def add_quarto(self, quarto):
        self.__quartos.append(quarto)

    def remover_quarto(self, quarto):
        self.__quartos.remove(quarto)

    def registrar_hospede(self, hospede):
        self.__hospedes.append(hospede)

    def buscar_quarto_por_numero(self, numero):
        for q in self.__quartos:
            if q.get_numero() == numero:
                return q
        return None

    def buscar_hospede_por_id(self, id_hospede):
        for h in self.__hospedes:
            if h.get_id() == id_hospede:
                return h
        return None


    def fazer_reserva(self, hospede, quarto):
        if quarto.esta_disponivel():
           if quarto.reservar():
            reserva = Reserva(hospede, quarto)
            self.__reservas.append(reserva)
            hospede.fazer_reserva(reserva)
            return reserva
        print("Quarto indisponivel.")
        return None

    def cancelar_reserva(self, reserva):
        if reserva in self.__reservas:
            self.__reservas.remove(reserva)
            quarto = reserva.get_quarto()
            quarto.liberar()
            hospede = reserva.get_hospede()
            hospede.cancelar_reserva(reserva)
            return True
        return False
    
    def listar_quartos(self):
        return list(self.__quartos)
    
    def listar_reservas(self):
        return list(self.__reservas)