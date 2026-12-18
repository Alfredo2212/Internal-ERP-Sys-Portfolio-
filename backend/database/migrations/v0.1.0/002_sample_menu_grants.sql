-- Sample migration only; production schema omitted.
-- Illustrates grant-only menu visibility (no role fallback).

CREATE TABLE IF NOT EXISTS sample_menu_registry (
    code            VARCHAR(32) PRIMARY KEY,
    label           VARCHAR(128) NOT NULL,
    parent_code     VARCHAR(32) REFERENCES sample_menu_registry(code),
    menu_group      VARCHAR(16) NOT NULL,
    sort_order      INTEGER NOT NULL DEFAULT 0,
    is_assignable   BOOLEAN NOT NULL DEFAULT FALSE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS sample_user_menu_grant (
    user_id         VARCHAR(64) NOT NULL,
    menu_code       VARCHAR(32) NOT NULL REFERENCES sample_menu_registry(code),
    is_granted      BOOLEAN NOT NULL DEFAULT TRUE,
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_by      VARCHAR(64),
    PRIMARY KEY (user_id, menu_code)
);

CREATE INDEX IF NOT EXISTS idx_sample_user_menu_grant_user
    ON sample_user_menu_grant (user_id)
    WHERE is_granted = TRUE;

-- Structural parent (not assignable)
INSERT INTO sample_menu_registry (code, label, parent_code, menu_group, sort_order, is_assignable)
VALUES
    ('GRP_U', 'Akun', NULL, 'U', 10, FALSE),
    ('GRP_P', 'Permintaan', NULL, 'P', 20, FALSE),
    ('GRP_L', 'Laporan', NULL, 'L', 30, FALSE),
    ('GRP_ADM', 'Administrasi', NULL, 'ADM', 40, FALSE)
ON CONFLICT (code) DO NOTHING;

-- Assignable leaves (sanitized demo codes)
INSERT INTO sample_menu_registry (code, label, parent_code, menu_group, sort_order, is_assignable)
VALUES
    ('U01', 'Profil', 'GRP_U', 'U', 11, TRUE),
    ('U07', 'Notifikasi', 'GRP_U', 'U', 12, TRUE),
    ('U10', 'Keluar', 'GRP_U', 'U', 19, TRUE),
    ('P01', 'Form Permintaan', 'GRP_P', 'P', 21, TRUE),
    ('L01', 'Laporan Ringkas', 'GRP_L', 'L', 31, TRUE),
    ('ADM01', 'Pengaturan Menu Pengguna', 'GRP_ADM', 'ADM', 41, TRUE)
ON CONFLICT (code) DO NOTHING;

-- Demo grants: visibility comes from these rows only (not from roles)
INSERT INTO sample_user_menu_grant (user_id, menu_code, is_granted, updated_by)
VALUES
    ('EMP001', 'U01', TRUE, 'seed'),
    ('EMP001', 'U07', TRUE, 'seed'),
    ('EMP001', 'U10', TRUE, 'seed'),
    ('EMP001', 'P01', TRUE, 'seed'),
    ('EMP002', 'U10', TRUE, 'seed'),
    ('EMP002', 'L01', TRUE, 'seed'),
    ('ADM001', 'U10', TRUE, 'seed'),
    ('ADM001', 'ADM01', TRUE, 'seed')
ON CONFLICT (user_id, menu_code) DO NOTHING;
