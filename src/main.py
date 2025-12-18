from __future__ import annotations

import argparse
import json
from typing import Any, Dict

from .pipeline.fusion_controller import build_default_controller


def run_demo() -> Dict[str, Any]:
    controller = build_default_controller()
    result = controller.run()
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="FusionNet Multimodal Agent Demo")
    parser.add_argument("--demo", action="store_true", help="Run the built-in demo pipeline")
    args = parser.parse_args()

    if args.demo:
        result = run_demo()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
