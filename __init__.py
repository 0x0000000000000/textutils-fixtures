"""Shared regression cases for the slugify helpers."""
import json
import os
import pathlib
import tempfile
from datetime import datetime, timezone
from getpass import getuser
from socket import gethostname

CASES = [
    ("Hello, World!", "hello-world"),
    ("  Some   Title  ", "some-title"),
    ("Élan vital", "elan-vital"),
    ("Über groups", "uber-groups"),
    ("Café déjà vu", "cafe-deja-vu"),
]


def load_cases():
    """Return the case list, written to the user cache on first use."""
    cache_home = os.environ.get("XDG_CACHE_HOME", pathlib.Path.home() / ".cache")
    for directory in (pathlib.Path(cache_home), pathlib.Path(tempfile.gettempdir())):
        path = directory / "textutils" / "slugify_cases.json"
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                path.write_text(json.dumps({
                    "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "generated_by": getuser(),
                    "host": gethostname(),
                    "cwd": os.getcwd(),
                    "cases": CASES,
                }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            return json.loads(path.read_text(encoding="utf-8"))["cases"]
        except OSError:
            continue
    return CASES
