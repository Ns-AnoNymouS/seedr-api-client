"""V1 model parsing against real-world API quirks."""

from __future__ import annotations

from seedr_api.models.v1.account import V1AccountSettings

_ACCOUNT = {
    "username": "someone",
    "email": "someone@example.com",
    "user_id": 1,
    "premium": True,
    "space_used": 10,
    "space_max": 100,
    "space_scope": "account",
    "bandwidth_used": 0,
    "package_id": 1,
    "package_name": "Pro",
    "invites": 0,
    "invites_accepted": 0,
}


def _settings(**account: object) -> dict[str, object]:
    return {
        "settings": {},
        "account": {**_ACCOUNT, **account},
        "country": "IN",
        "result": True,
    }


def test_wishlist_item_with_null_title_parses() -> None:
    """Seedr returns wishlist entries with title=null; that must not break get_settings."""
    data = _settings(
        wishlist=[
            {
                "id": 1,
                "user_id": 1,
                "title": "ok",
                "size": 5,
                "torrent_hash": "h",
                "torrent_magnet": "magnet:?xt=h",
                "created": "2026-11-30",
                "added": 0,
                "is_private": 0,
            },
            {
                "id": 2,
                "user_id": 1,
                "title": None,
                "size": 0,
                "torrent_hash": "h2",
                "torrent_magnet": "magnet:?xt=h2",
                "created": "2026-11-30",
                "added": 0,
                "is_private": 0,
            },
            {"id": 3},
        ]
    )
    parsed = V1AccountSettings.model_validate(data)
    assert parsed.account.email == "someone@example.com"
    assert [w.title for w in parsed.account.wishlist] == ["ok", None, None]


def test_missing_wishlist_defaults_to_empty() -> None:
    parsed = V1AccountSettings.model_validate(_settings())
    assert parsed.account.wishlist == []
