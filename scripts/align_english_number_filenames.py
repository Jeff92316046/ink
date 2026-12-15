#!/usr/bin/env python3
"""Rename English-number SVG files to match Barney9211/ML_HW09_Dataset."""

import argparse
import string
from pathlib import Path


SPECIAL_RENAMES = {
    "%.svg": "U+25.svg",
    "U+22.svg": '".svg',
    "U+2A.svg": "*.svg",
    "U+3A.svg": ":.svg",
    "U+3C.svg": "<.svg",
    "U+3E.svg": ">.svg",
    "U+7C.svg": "|.svg",
}

GREEK_LOWERCASE = "αβγδεζηθικλμνξοπρστυφχψω"
FULLWIDTH_LOWERCASE = "ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ"


def build_renames() -> dict[str, str]:
    renames = dict(SPECIAL_RENAMES)
    for letters in (string.ascii_lowercase, GREEK_LOWERCASE, FULLWIDTH_LOWERCASE):
        renames.update({f"{letter}-2.svg": f"{letter}.svg" for letter in letters})
    return renames


def plan_directory(directory: Path, renames: dict[str, str]) -> list[tuple[Path, Path]]:
    if not directory.is_dir():
        raise FileNotFoundError(f"資料夾不存在：{directory}")

    plan = []
    for old_name, new_name in renames.items():
        source = directory / old_name
        destination = directory / new_name
        if source.exists() and destination.exists():
            raise FileExistsError(f"來源和目標檔案都存在：{source}、{destination}")
        if source.exists():
            if not source.is_file():
                raise OSError(f"來源不是一般檔案：{source}")
            plan.append((source, destination))
        elif not destination.is_file():
            raise FileNotFoundError(f"來源和目標檔案都不存在：{source}、{destination}")
    return plan


def main() -> None:
    parser = argparse.ArgumentParser(description="將英文數字資料夾的 SVG 檔名改成參考專案的格式。")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="實際執行改名；未指定時只預覽。",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    dataset = root / "font_dataset" / "英文數字"
    renames = build_renames()
    plans = [
        (style, plan_directory(dataset / style, renames))
        for style in ("工整", "潦草")
    ]

    count = 0
    for style, plan in plans:
        for source, destination in plan:
            print(f"{style}: {source.name} -> {destination.name}")
            if args.apply:
                source.rename(destination)
            count += 1

    if args.apply:
        print(f"完成，共改名 {count} 個檔案。")
    else:
        print(f"預覽完成，共 {count} 個檔案待改名。要實際改名請加上 --apply。")


if __name__ == "__main__":
    main()
