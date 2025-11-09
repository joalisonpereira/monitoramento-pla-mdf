import serial
import requests
import time

# --- CONFIGURAÇÕES - ALTERE ESTAS VARIÁVEIS ---
# "Write API Key" do ThingSpeak
THINGSPEAK_API_KEY = 'XKX4PP6K65NSWIF3'

# Defina a porta serial do seu Arduino.
# No Windows, pode ser 'COM3', 'COM4', etc.
# No Linux, pode ser '/dev/ttyACM0' ou '/dev/ttyUSB0'.
# No macOS, pode ser '/dev/cu.usbmodem...'.
# Verifique a porta correta na sua Arduino IDE.
SERIAL_PORT = '/dev/ttyACM0'

# URL da API do ThingSpeak
THINGSPEAK_URL = 'https://api.thingspeak.com/update'

# --- FIM DAS CONFIGURAÇÕES ---

def send_to_thingspeak(temp, hum):
    """Envia os dados de temperatura e umidade para o ThingSpeak."""
    payload = {
        'api_key': THINGSPEAK_API_KEY,
        'field1': temp,
        'field2': hum
    }
    try:
        response = requests.post(THINGSPEAK_URL, data=payload)
        print(f"Dados enviados! Temp: {temp}°C, Umid: {hum}%. Status: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com o ThingSpeak: {e}")

def main():
    """Função principal que lê a porta serial e inicia o envio."""
    print("Iniciando monitoramento. Pressione Ctrl+C para parar.")
    try:
        # Inicia a conexão com a porta serial
        arduino = serial.Serial(SERIAL_PORT, 9600, timeout=1)
        # Espera um pouco para a conexão serial estabilizar
        time.sleep(2) 

        while True:
            # Lê uma linha da porta serial
            line = arduino.readline().decode('utf-8').strip()
            
            # Verifica se a linha não está vazia
            if line:
                try:
                    # Tenta separar os valores de temperatura e umidade
                    temperatura, umidade = line.split(',')
                    # Envia para o ThingSpeak
                    send_to_thingspeak(temperatura, umidade)
                except ValueError:
                    # Se a linha não estiver no formato esperado, ignora
                    print(f"Dado mal formatado recebido: {line}")
            
            # Espera um pouco antes da próxima leitura/envio
            # O ThingSpeak gratuito tem um limite de ~15 segundos por atualização
            time.sleep(15)

    except serial.SerialException as e:
        print(f"Erro: Não foi possível abrir a porta serial '{SERIAL_PORT}'.")
        print("Verifique se a porta está correta e se não está sendo usada por outro programa (como o Serial Monitor da Arduino IDE).")
    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")
    finally:
        if 'arduino' in locals() and arduino.is_open:
            arduino.close()
            print("Porta serial fechada.")

if __name__ == '__main__':
    main()