import os

import mysql.connector
from mysql.connector import Error


def conectar():
    return mysql.connector.connect(
        host=os.getenv("OUVIDORIA_DB_HOST", "localhost"),
        port=int(os.getenv("OUVIDORIA_DB_PORT", "3306")),
        user=os.getenv("OUVIDORIA_DB_USER", "root"),
        password=os.getenv("OUVIDORIA_DB_PASSWORD", ""),
        database=os.getenv("OUVIDORIA_DB_NAME", "ouvidoria"),
    )


def encerrar_conexao(conexao):
    if conexao and conexao.is_connected():
        conexao.close()


def listar_manifestacoes(conexao):
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "SELECT id, nome, mensagem, criado_em "
            "FROM manifestacoes ORDER BY id"
        )
        return cursor.fetchall()
    finally:
        cursor.close()


def buscar_por_id(conexao, indice):
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "SELECT id, nome, mensagem, criado_em "
            "FROM manifestacoes WHERE id = %s",
            (indice,),
        )
        return cursor.fetchall()
    finally:
        cursor.close()


def buscar_por_nome(conexao, nome):
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "SELECT id, nome, mensagem, criado_em "
            "FROM manifestacoes WHERE nome LIKE %s ORDER BY id",
            (f"%{nome}%",),
        )
        return cursor.fetchall()
    finally:
        cursor.close()


def adicionar_manifestacao(conexao, nome, mensagem):
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "INSERT INTO manifestacoes (nome, mensagem) VALUES (%s, %s)",
            (nome, mensagem),
        )
        conexao.commit()
        return cursor.lastrowid
    except Error:
        conexao.rollback()
        raise
    finally:
        cursor.close()
