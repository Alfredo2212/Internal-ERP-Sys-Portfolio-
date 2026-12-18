"""Client-side grant-only menu checks (portfolio sample).

Mirrors the desktop pattern: load granted codes once, then gate every
menu / feature with ``menu_on`` — never by role name.

Sample only; production shell and full menubar omitted.
"""

from __future__ import annotations

from typing import Iterable, Optional, Sequence, Set


def normalize_codes(codes: Optional[Iterable[str]]) -> Set[str]:
    if not codes:
        return set()
    return {str(c).strip() for c in codes if str(c).strip()}


class MenuAccess:
    """In-memory grant set for the logged-in user."""

    def __init__(self, granted_codes: Optional[Iterable[str]] = None) -> None:
        self._granted: Set[str] = normalize_codes(granted_codes)

    def load(self, granted_codes: Iterable[str]) -> None:
        """Replace the grant set (e.g. after /menus/mine)."""
        self._granted = normalize_codes(granted_codes)

    def menu_on(self, code: str) -> bool:
        """True if menu code is granted — grant-only; no role fallback."""
        needle = str(code or "").strip()
        return bool(needle) and needle in self._granted

    def menu_any(self, codes: Sequence[str]) -> bool:
        return any(self.menu_on(c) for c in codes)

    def require(self, code: str, feature_label: str = "fitur ini") -> tuple[bool, str]:
        """Return (ok, message). Message is Indonesian denial copy when blocked."""
        if self.menu_on(code):
            return True, ""
        label = (feature_label or "fitur ini").strip() or "fitur ini"
        return False, f"Anda tidak memiliki izin untuk mengakses {label}."
