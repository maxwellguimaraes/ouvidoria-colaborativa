CREATE DATABASE IF NOT EXISTS ouvidoria
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE ouvidoria;

CREATE TABLE IF NOT EXISTS manifestacoes (
    id INT NOT NULL AUTO_INCREMENT,
    nome VARCHAR(150) NOT NULL,
    mensagem TEXT NOT NULL,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_manifestacoes_nome (nome)
);
