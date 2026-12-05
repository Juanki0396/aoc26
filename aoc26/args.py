from argparse import ArgumentParser
import pathlib
from typing import Any

def load_args(prog: str) -> dict[str,Any]:
    parser = ArgumentParser(prog)
    parser.add_argument("input", type=pathlib.Path)
    parser.add_argument("-s", "--second", action="store_true")
    args = parser.parse_args()
    return { "input": args.input,
             "second": args.second
            }
