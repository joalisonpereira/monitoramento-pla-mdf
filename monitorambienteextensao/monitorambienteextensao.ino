// Inclui as bibliotecas necessárias
#include <DHT.h>

// Define o pino em que o sensor de dados está conectado
#define DHTPIN 2

// Define o tipo de sensor (DHT11)
#define DHTTYPE DHT11

// Inicializa o sensor
DHT dht(DHTPIN, DHTTYPE);

void setup() {
  // Inicia a comunicação serial a 9600 bps
  Serial.begin(9600);
  
  // Inicia o sensor DHT
  dht.begin();
}

void loop() {
  // Espera 5 segundos entre as medições para não sobrecarregar o sensor
  delay(5000);

  // Lê a umidade
  float h = dht.readHumidity();
  // Lê a temperatura em Celsius
  float t = dht.readTemperature();

  // Verifica se a leitura falhou e sai da função para tentar novamente
  if (isnan(h) || isnan(t)) {
    Serial.println("Falha ao ler o sensor DHT!");
    return;
  }

  // Envia os dados pela porta serial no formato "temperatura,umidade"
  // Exemplo: "25.50,60.20"
  Serial.print(t);
  Serial.print(",");
  Serial.println(h);
}