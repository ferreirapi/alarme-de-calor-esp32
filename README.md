# 🌡️ Alarme de calor com ESP32

## O que eu aprendi

- Dá pra ensinar a placa a decidir sozinha: ela mede a temperatura, compara com um limite e age (perceber → decidir → agir).
- O sensor DHT22 só consegue medir a cada 2 segundos, por isso o código espera 2 segundos (time.sleep(2)) antes de medir de novo.
-  A placa faz uma coisa de cada vez: enquanto o LED pisca, ela não mede. Deixar o pisca mais rápido fez a temperatura atualizar mais rápido.
