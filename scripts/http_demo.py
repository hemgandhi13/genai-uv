from __future__ import annotations

import requests
from common import DEFAULT_HTTP_TIMEOUT


def get_cat_fact() -> str:

    r = requests.get("https://catfact.ninja/fact", timeout=DEFAULT_HTTP_TIMEOUT)
    r.raise_for_status()
    return r.json()["fact"]


# ... rest stays the same
