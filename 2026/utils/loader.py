from pathlib import Path


def read_input(source_file: str, filename: str = "input.txt") -> str:
    path = Path(source_file).resolve().parent / filename
    return path.read_text(encoding="utf-8")


def read_lines(source_file: str, filename: str = "input.txt") -> list[str]:
    return read_input(source_file, filename).splitlines()


def read_ints(source_file: str, filename: str = "input.txt") -> list[int]:
    return [int(line) for line in read_lines(source_file, filename)]
