from funcionario import Funcionario
from hospede import Hospede
from hotel import Hotel
from quarto import Quarto


def demonstracao_simples():
    print("=== Demonstração simples do sistema de reservas ===")


    hotel = Hotel()
    func = Funcionario(1, "Vitoria", "vitoria@hotel.com")
    hosp1 = Hospede(2, "Clara", "clara@gmail.com")
    hosp2 = Hospede(3, "João", "joao@gmail.com")


    q101 = Quarto(101, "Casal")
    q102 = Quarto(102, "Solteiro")
    q201 = Quarto(201, "Casal")

  
    func.add_quarto(hotel, q101)
    func.add_quarto(hotel, q102)
    func.add_quarto(hotel, q201)

    func.registrar_hospede(hotel, hosp1)
    func.registrar_hospede(hotel, hosp2)


    reserva1 = hotel.fazer_reserva(hosp1, q101)
    print("\nReserva 1 criada?", reserva1 is not None)

    reserva2 = hotel.fazer_reserva(hosp2, q101)
    print("Reserva 2 (mesmo quarto) criada?", reserva2 is not None)

    print(f"\nReservas de {hosp1.get_nome()} ANTES de cancelar:")
    for r in hosp1.consultar_reservas():
        print(f"→ Quarto {r.get_quarto().get_numero()}")
    print("Quarto 101 disponível?", q101.esta_disponivel())

    if reserva1:
        func.cancelar_reserva(hotel, reserva1)
        print("\nReserva 1 cancelada.")

    reserva3 = hotel.fazer_reserva(hosp2, q101)
    print("Reserva 3 (após cancelamento) criada?", reserva3 is not None)

    print(f"\nReservas de {hosp2.get_nome()} DEPOIS do cancelamento:")
    for r in hosp2.consultar_reservas():
        print(f"→ Quarto {r.get_quarto().get_numero()}")
    print("Quarto 101 disponível agora?", q101.esta_disponivel())


def mostrar_menu():
    print("\n=== MENU DO HOTEL ===")
    print("1 - Cadastrar quarto")
    print("2 - Cadastrar hóspede")
    print("3 - Fazer reserva")
    print("4 - Listar reservas")
    print("5 - Sair")


def executar_menu():
    hotel = Hotel()
    func = Funcionario(1, "Vitoria", "vitoria@hotel.com")

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            numero = int(input("Número do quarto: "))
            tipo = input("Tipo do quarto: ")
            quarto = Quarto(numero, tipo)
            func.add_quarto(hotel, quarto)
            print("Quarto cadastrado com sucesso.")

        elif opcao == "2":
            id_h = int(input("ID do hóspede: "))
            nome = input("Nome: ")
            email = input("Email: ")
            hosp = Hospede(id_h, nome, email)
            func.registrar_hospede(hotel, hosp)
            print("Hóspede cadastrado com sucesso.")

        elif opcao == "3":
            id_h = int(input("ID do hóspede: "))
            num_q = int(input("Número do quarto: "))

            hosp = hotel.buscar_hospede_por_id(id_h)
            quarto = hotel.buscar_quarto_por_numero(num_q)

            if not hosp:
                print("Hóspede não encontrado.")
            elif not quarto:
                print("Quarto não encontrado.")
            else:
                reserva = hotel.fazer_reserva(hosp, quarto)
                if reserva:
                    print("Reserva realizada com sucesso.")

        elif opcao == "4":
            print("\nReservas ativas:")
            for r in hotel.listar_reservas():
                print(f"Hóspede {r.get_hospede().get_nome()} -> Quarto {r.get_quarto().get_numero()}")

        elif opcao == "5":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida.")


def main():
    demonstracao_simples()
    executar_menu()


if __name__ == "__main__":
    main()
