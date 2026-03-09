# Sistema desenvolvido para a matéria de Experiencia Criativa do curso de Ciência da Computação.

### Desenvolvido por: Carlos Morciani e Hiago Bernardo da Silva
---

Sistema desenvolvido para a matéria de Experiencia Criativa do curso de Ciência da Computação.
O projeto consiste em um sistema de monitoramento e controle da umidade e temperatura do solo, utilizando sensores e atuadores conectados a um dispositivo ESP32.
As leituras coletadas pelos sensores são enviadas para um servidor por meio do protocolo MQTT, utilizando um broker responsável pela comunicação entre a ESP32  e a aplicação web  .
O sistema possui um mecanismo de irrigação automática, que é acionado quando os valores de umidade ou temperatura atingem níveis críticos previamente definidos. Dessa forma, é possível manter condições adequadas para o solo de forma automatizada.
As informações coletadas são exibidas em um site de monitoramento, permitindo acompanhar em tempo real os dados obtidos pelos sensores. Além disso, todas as leituras podem ser exportadas em arquivos .txt, possibilitando a realização de análises dos dados registrados.

## Manual
- Crie o banco de dados "projetoec" na maquina local
- Faça os inserts que esta disponiveis no repositório no arquivo "initial.sql"
- Instale as bibliotecas necessarias utilizando a linha de comando presente no arquivo "bibliotecas_flask.txt"
- Acesse o site do broker, recomendo utilizar o HiveMQ, em seguida cadastre os dados tópicos presentes no arquivo "bibliotecas_flask.txt"
- Rode o programa

## Dispositivos Utilizados

### Sistema Embarcado
- ESP32

### Sensores
- Sensor DHT22
- Sensor de leitura de umidade do solo
- Sensor DS18B20

### Atuadores
- Relé
- Mini Bomba d'água

### Fonte de alimentação:
- Modeleo: EP-7058
  - 240v
  - 50/60HZ 300mA
  - DC5V = 2.1A
 
---

<table>
<tr>
  <td align="center">
    <img src="https://github.com/user-attachments/assets/05d3a697-2d73-405b-b914-a5198a679348" width="120"><br>ESP32
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/c4375234-5865-48e4-9eed-8e3c0e2e16d2" width="120"><br>Bomba d'água
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/e6a0ed93-6f38-4827-9de2-549ad97f1c1d" width="120"><br>Sensor de Umidade do Solo
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/5d71ddd6-de83-44b3-becc-56162bfb6e18" width="120"><br>DS18B20
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/c0c0ef2a-818d-446e-b3ea-c0d137cc1b99" width="120"><br>Módulo Relé
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/5435d386-7661-42e2-a40b-dcebd2d953a7" width="120"><br>DHT22
  </td>
  
  <td align="center">
    <img src="https://github.com/user-attachments/assets/01d9f48c-bc54-4763-ab56-486b4bdb6f12" width="120"><br>Fonte de alimentação
  </td>
</tr>
</table>

---
## Aplicação WEB
A aplicação web possui controle de usuários, onde apenas administradores podem realizar operações de CRUD (criar, visualizar, atualizar e excluir) de usuários, sensores e atuadores.
Usuários comuns podem apenas visualizar as leituras dos sensores, realizar o download desses dados e verificar o estado dos atuadores (ligado/desligado).
Além disso, a aplicação web permite ligar e desligar os atuadores manualmente, facilitando o controle dos dispositivos presentes na plantação agrícola.

## Telas

<img src="https://github.com/user-attachments/assets/7e8dee5f-bded-4b4b-b6ba-aedba1e64501" width="1200"><br>
Página inicial

<img src="https://github.com/user-attachments/assets/09a97b1b-54c1-4c41-8ae0-b1df041528af" width="1200"><br>
Listar Sensores

<img src="https://github.com/user-attachments/assets/963866c8-7639-4463-a6b6-331bcd263231" width="1200"><br>
Listar Atuadores

<img src="https://github.com/user-attachments/assets/fbf1c235-cc1e-40ae-a45b-26bb539d407d" width="1200"><br>
Listar Usuários


<img src="https://github.com/user-attachments/assets/e453248b-3841-4df3-a419-a12f9843929a" width="1200"><br>
Cadastro de Sensores

<img src="https://github.com/user-attachments/assets/0f1e2053-3f04-4006-9e69-94d1bb0f9195" width="1200"><br>
Cadastro de Atuadores

<img src="https://github.com/user-attachments/assets/959ea9b6-b884-44a0-b1ef-df62527b0dc3" width="1200"><br>
Cadastro de Usuários


<img src="https://github.com/user-attachments/assets/fe220b44-7b3c-4d1c-abda-84eb5031c8d3" width="1200"><br>
Remover Sensores

<img src="https://github.com/user-attachments/assets/9c7772d2-99bf-4d01-8460-3a8cba704ac0" width="1200"><br>
Remover Atuadores 

<img src="https://github.com/user-attachments/assets/d284b9eb-7ffa-429c-8a40-44950d74f631" width="1200"><br>
Remover Usuários


