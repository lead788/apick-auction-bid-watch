#!/usr/bin/env python3
"""경매 물건 가격·기일 변동 감시 — 관심 조건의 경매 물건을 정기적으로 조회해 최저가·매각기일·상태가 바뀐 물건만 알려 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
