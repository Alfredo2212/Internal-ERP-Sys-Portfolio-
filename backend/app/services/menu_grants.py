"""Grant-only menu visibility (portfolio sample).

Menus are shown only when an explicit per-user grant exists.
Role membership is never used as a fallback — even a director role
cannot unlock a menu that was not granted.

Sample only; production registry, unit codes, and admin UI omitted.
"""

from __future__ import annotations

from typing import Iterable, Optional, Sequence, Set


def normalize_codes(codes: Optional[Iterable[str]]) -> Set[str]:
    """Return a clean set of non-empty menu codes."""
    if not codes:
        return set()
    return {str(c).strip() for c in codes if str(c).strip()}


def menu_is_visible(granted_codes: Iterable[str], code: str) -> bool:
    """True only if ``code`` is in the explicit grant set.

    No role lookup. No group inheritance. Grant-only.
    """
    needle = str(code or "").strip()
    if not needle:
        return False
    return needle in normalize_codes(granted_codes)


def any_menu_visible(granted_codes: Iterable[str], codes: Sequence[str]) -> bool:
    """True if any of ``codes`` is explicitly granted."""
    granted = normalize_codes(granted_codes)
    return any(menu_is_visible(granted, c) for c in codes)


def resolve_visible_menus(
    *,
    granted_codes: Iterable[str],
    role_names: Optional[Iterable[str]] = None,
) -> Set[str]:
    """Resolve visible menus from grants only.

    ``role_names`` is accepted for API symmetry with older callers but is
    intentionally ignored — there is no role fallback.
    """
    _ = role_names  # noqa: F841 — kept to document the non-fallback contract
    return normalize_codes(granted_codes)


def filter_assignable_granted(
    *,
    assignable_codes: Iterable[str],
    granted_codes: Iterable[str],
) -> list[str]:
    """Intersection of assignable registry codes and explicit user grants."""
    assignable = normalize_codes(assignable_codes)
    granted = normalize_codes(granted_codes)
    return sorted(assignable & granted)


def access_denied_message(feature_label: str = "fitur ini") -> str:
    """Indonesian denial copy used by client popups / API detail."""
    label = (feature_label or "fitur ini").strip() or "fitur ini"
    return f"Anda tidak memiliki izin untuk mengakses {label}."
