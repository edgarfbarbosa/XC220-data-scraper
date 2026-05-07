CREATE TABLE IF NOT EXISTS devices (
    login TEXT PRIMARY KEY NOT NULL,
    wan_primary_dns TEXT,
    wan_secondary_dns TEXT,
    mtu TEXT,
    lan_primary_dns TEXT,
    lan_secondary_dns TEXT,
    rx TEXT,
    tx TEXT
);
