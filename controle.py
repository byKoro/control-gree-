import asyncio
from greeclimate.device import Device, DeviceInfo, Mode

def mostrar_menu():
    print("\n=== Controle Gree ===")
    print("1 - Ligar")
    print("2 - Desligar")
    print("3 - Definir temperatura")
    print("4 - Mudar modo")
    print("5 - Ver status atual")
    print("0 - Sair")
    return input("Escolha uma opção: ")

async def main():
    IP_DO_AR = "192.168.1.22"
    MAC_DO_AR = "c0:39:37:63:33:c2"
    
    print(f"Tentando conectar diretamente ao ar-condicionado no IP: {IP_DO_AR}...")

    try:
        device_info = DeviceInfo(ip=IP_DO_AR, port=7000, mac=MAC_DO_AR, name="Ar Condicionado")
        ar = Device(device_info)
        await ar.bind()
        print("Conexão bem-sucedida!")

    except Exception as e:
        print(f"\nERRO: Não foi possível conectar ao ar-condicionado.")
        print(f"Verifique se o IP {IP_DO_AR} está correto e se o aparelho está ligado na rede.")
        print(f"Detalhe do erro: {e}")
        return

    modos = [Mode.Auto, Mode.Cool, Mode.Heat, Mode.Dry, Mode.Fan]
    modos_nomes = [m.name.lower() for m in modos]

    while True:
        opcao = mostrar_menu()

        # --- CORREÇÃO APLICADA AQUI ---
        if opcao == '1':
            ar.power = True
            await ar.push_state_update()
            print("Comando para LIGAR enviado.")

        # --- CORREÇÃO APLICADA AQUI ---
        elif opcao == '2':
            ar.power = False
            await ar.push_state_update()
            print("Comando para DESLIGAR enviado.")

        elif opcao == '3':
            try:
                temp = int(input("Digite a temperatura desejada (°C): "))
                ar.target_temperature = temp
                await ar.push_state_update()
                print(f"Comando para definir temperatura para {temp}°C enviado.")
            except ValueError:
                print("Por favor, digite um número válido.")

        elif opcao == '4':
            try:
                print("Modos disponíveis:")
                for i, m in enumerate(modos_nomes):
                    print(f"{i+1} - {m}")
                escolha = int(input("Escolha o modo (número): "))
                if 1 <= escolha <= len(modos):
                    modo_escolhido = modos[escolha - 1]
                    ar.mode = modo_escolhido
                    await ar.push_state_update()
                    print(f"Comando para definir modo para {modos_nomes[escolha - 1]} enviado.")
                else:
                    print("Escolha inválida.")
            except ValueError:
                print("Por favor, digite um número válido.")
        
        elif opcao == '5':
            print("\nBuscando status do aparelho...")
            await ar.update_state()
            print("--- STATUS ATUAL (do ponto de vista do script) ---")
            print(f"  Ligado: {ar.power}")
            print(f"  Modo: {ar.mode.name if ar.mode else 'Desconhecido'}")
            print(f"  Temperatura Alvo: {ar.target_temperature}°C")
            print(f"  Temperatura Ambiente: {ar.current_temperature}°C")
            print(f"  Velocidade do Ventilador: {ar.fan_speed.name if ar.fan_speed else 'Desconhecido'}")
            print("-----------------------------------------------------")

        elif opcao == '0':
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    if asyncio.get_event_loop_policy().get_event_loop() is None:
         asyncio.set_event_loop(asyncio.ProactorEventLoop())
    asyncio.run(main())