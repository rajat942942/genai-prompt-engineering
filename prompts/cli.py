import json
import sys
from pathlib import Path

from prompts.templates import support_summary


def main(path: str) -> None:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    print(support_summary(payload["ticket"]))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python -m prompts.cli examples/request.json")
    main(sys.argv[1])
