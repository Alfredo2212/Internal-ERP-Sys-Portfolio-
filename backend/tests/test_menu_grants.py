"""Tests for grant-only menu visibility (no role fallback).

Sample only — does not encode production business rules.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow `backend.app...` imports when running from repo root.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.app.services.menu_grants import (  # noqa: E402
    access_denied_message,
    any_menu_visible,
    filter_assignable_granted,
    menu_is_visible,
    resolve_visible_menus,
)
from client.utils.menu_access import MenuAccess  # noqa: E402


def test_menu_visible_only_when_explicitly_granted():
    granted = {"U01", "U10"}
    assert menu_is_visible(granted, "U01") is True
    assert menu_is_visible(granted, "P01") is False
    assert menu_is_visible(granted, "") is False


def test_roles_do_not_unlock_menus():
    """Director / admin role names must not add menus without a grant row."""
    visible = resolve_visible_menus(
        granted_codes={"U10"},
        role_names=["direksi", "admin", "hrd"],
    )
    assert visible == {"U10"}
    assert "ADM01" not in visible
    assert "P01" not in visible


def test_empty_grants_means_no_menus_even_with_roles():
    visible = resolve_visible_menus(
        granted_codes=[],
        role_names=["direksi"],
    )
    assert visible == set()


def test_filter_assignable_intersection():
    codes = filter_assignable_granted(
        assignable_codes=["U01", "U07", "P01", "L01"],
        granted_codes=["U01", "L01", "HACK99"],
    )
    assert codes == ["L01", "U01"]


def test_any_menu_visible():
    assert any_menu_visible({"U01", "U10"}, ["P01", "U01"]) is True
    assert any_menu_visible({"U10"}, ["P01", "L01"]) is False


def test_access_denied_message_indonesian():
    msg = access_denied_message("Pengaturan Menu")
    assert "Anda tidak memiliki izin" in msg
    assert "Pengaturan Menu" in msg


def test_client_menu_access_require():
    access = MenuAccess(["U01", "U10"])
    ok, _ = access.require("U01", "Profil")
    assert ok is True

    blocked, detail = access.require("ADM01", "Pengaturan Menu Pengguna")
    assert blocked is False
    assert "Anda tidak memiliki izin" in detail
    assert "Pengaturan Menu Pengguna" in detail


def test_client_ignores_role_notion():
    """Client helper has no role API — only grant codes matter."""
    access = MenuAccess([])
    assert access.menu_on("U01") is False
    access.load(["U07"])
    assert access.menu_on("U07") is True
    assert access.menu_any(["U01", "U07"]) is True
