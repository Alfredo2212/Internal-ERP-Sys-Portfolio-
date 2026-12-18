"""Sample menus router — grant-only visibility demo.

Sample only; production auth and full registry omitted.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query

from backend.app.services.menu_grants import (
    access_denied_message,
    filter_assignable_granted,
    menu_is_visible,
    resolve_visible_menus,
)

router = APIRouter(prefix="/menus", tags=["menus"])

# Tiny in-memory demo registry (sanitized labels). Not production data.
_SAMPLE_ASSIGNABLE = ("U01", "U07", "U10", "P01", "L01", "ADM01")
_SAMPLE_GRANTS = {
    # employee with profile + notifications + leave request
    "EMP001": {"U01", "U07", "U10", "P01"},
    # reporting-only user
    "EMP002": {"U10", "L01"},
    # admin menu allocator (matches screenshot concept)
    "ADM001": {"U10", "ADM01"},
}


@router.get("/mine")
def my_menus(
    user_id: str = Query(..., description="Demo user id (no auth in sample)"),
    role: str | None = Query(None, description="Ignored on purpose — no role fallback"),
) -> dict:
    """Return granted menu codes for a demo user.

    Passing a role does not add menus. Empty grant set → empty codes.
    """
    uid = (user_id or "").strip()
    if not uid:
        raise HTTPException(status_code=400, detail="user_id wajib diisi.")

    granted = _SAMPLE_GRANTS.get(uid, set())
    visible = resolve_visible_menus(granted_codes=granted, role_names=[role] if role else None)
    codes = filter_assignable_granted(
        assignable_codes=_SAMPLE_ASSIGNABLE,
        granted_codes=visible,
    )
    return {
        "success": True,
        "use_menu_grants": True,
        "user_id": uid,
        "role_ignored": role,
        "codes": codes,
    }


@router.get("/check/{code}")
def check_menu(
    code: str,
    user_id: str = Query(...),
) -> dict:
    """Check a single menu code (grant-only)."""
    granted = _SAMPLE_GRANTS.get((user_id or "").strip(), set())
    allowed = menu_is_visible(granted, code)
    if not allowed:
        return {
            "success": True,
            "allowed": False,
            "detail": access_denied_message(f"menu {code}"),
        }
    return {"success": True, "allowed": True, "code": code}
