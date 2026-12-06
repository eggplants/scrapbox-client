"""Shared helpers for the tests."""

from __future__ import annotations

from http import HTTPStatus

import httpx2
import pytest


def skip_if_gyazo_unavailable(direct_url: str) -> None:
    """Skip the running test when Gyazo is not serving the file right now.

    Gyazo answers 503 ("this content is temporarily unavailable") for some of its
    files for days at a time. That is an outage on their side, not a regression here.

    Args:
        direct_url: The i.gyazo.com URL the test ends up downloading.
    """
    response = httpx2.head(direct_url)
    if response.status_code == HTTPStatus.SERVICE_UNAVAILABLE:
        pytest.skip(f"Gyazo is temporarily not serving {direct_url}")
