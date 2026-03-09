CREATE DATABASE projetoec;
CREATE USER user1 IDENTIFIED BY "user1";
GRANT ALL ON *.* TO user1 WITH GRANT OPTION;

INSERT INTO projetoec.usuarios(nome,email,cpf,telefone,senha,dataNasc,cargo)
VALUES ("User1","usuario1@email.com","12345678901","41999998888","12345","2000-01-01","admin");

INSERT INTO projetoec.usuarios(nome,email,cpf,telefone,senha,dataNasc,cargo)
VALUES ("User2","usuario2@email.com","12345678902","41999998808","1234","2000-01-01","user");

INSERT INTO projetoec.sensores(modelo,quantidade,leitura,usuario_id,topico)
VALUES ("DHT22","1","0","1","/dht_valor");

INSERT INTO projetoec.sensores(modelo,quantidade,leitura,usuario_id,topico)
VALUES ("UMIDADE DO SOLO","1","0","1","/umidade_solo");

INSERT INTO projetoec.sensores(modelo,quantidade,leitura,usuario_id,topico)
VALUES ("DS18B20","1","0","1","/temperatura_solo");

INSERT INTO projetoec.atuadores(modelo,quantidade,usuario_id)
VALUES ("Relé","1","1");

INSERT INTO projetoec.atuadores(modelo,quantidade,usuario_id)
VALUES ("Bomba d' Água","1","1");