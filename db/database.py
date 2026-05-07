import sqlite3
from pathlib import Path

DB_PATH = Path('db.sqlite')

def get_connection():
    """
    Retorna conexão SQLite.
    """
    return sqlite3.connect(DB_PATH)

def init_db():
    """
    Inicializa estrutura do banco.
    """
    conn = get_connection()

    with open('db/schema.sql', encoding='utf-8') as schema:
        conn.executescript(schema.read())

    conn.close()

def save_device_data(data: dict):
    """
    Salva ou atualiza dispositivo.
    """
    conn = get_connection()

    conn.execute("""
        INSERT INTO devices (
            login,
            wan_primary_dns,
            wan_secondary_dns,
            mtu,
            lan_primary_dns,
            lan_secondary_dns,
            rx,
            tx
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

        ON CONFLICT(login)
        DO UPDATE SET
            wan_primary_dns = excluded.wan_primary_dns,
            wan_secondary_dns = excluded.wan_secondary_dns,
            mtu = excluded.mtu,
            lan_primary_dns = excluded.lan_primary_dns,
            lan_secondary_dns = excluded.lan_secondary_dns,
            rx = excluded.rx,
            tx = excluded.tx
    """, (
        data['pppoe']['login'],
        data['wan']['dns1'],
        data['wan']['dns2'],
        data['pppoe']['mtu'],
        data['lan']['dns1'],
        data['lan']['dns2'],
        data['optical']['rx'],
        data['optical']['tx']
    ))

    conn.commit()
    conn.close()
