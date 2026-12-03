import json
import sys
from urllib.error import HTTPError
from urllib.request import urlopen


def check(url: str) -> int:
    try:
        with urlopen(url, timeout=5) as response:
            result = json.load(response)
    except HTTPError as error:
        print(f"Checkout failed (HTTP {error.code}): {error.read().decode(errors='replace')}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Checkout failed: {error}", file=sys.stderr)
        return 1

    if result != {"total": 1250}:
        print(f"Unexpected checkout response: {result!r}", file=sys.stderr)
        return 1
    print("Checkout OK: total = 1250")
    return 0


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080/api/checkout"
    sys.exit(check(url))
