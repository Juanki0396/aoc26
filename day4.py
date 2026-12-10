from aoc26.args import load_args
from itertools import product

def generate_barcode(pattern: str, length: int) -> str:
    n = length // len(pattern) + 1
    return (pattern * n)[:length+1]

def compare_barcodes(bar1: str, bar2: str) -> bool:
    return all(
        map(
            lambda x: x[0] == "?" or x[1] =="?" or x[0] == x[1],
            zip(bar1,bar2)
        )
    )

def extract_uniq(barcode:str) -> set[str]:
    return {x for x in barcode if x != "?"}

def get_min_ptr(barcode:str, debug:bool=False) -> str:
    uniques = extract_uniq(barcode)

    for n in range(1,len(barcode) + 1):
        for p in product(uniques, repeat=n):
            p = "".join(p)
            bar_ptr = generate_barcode(p, len(barcode))
            if debug: print(f"Generated barcode: {bar_ptr}")
            if compare_barcodes(barcode, bar_ptr):
                return p
    return "r"




def main():
    args = load_args("Day4")
    total = 0
    full_barcode = ""
    with open(args["input"],"r") as file:
        for line in file:
            line = line.strip()
            full_barcode += line
            p = get_min_ptr(line)
            total += len(p)
    print(f"El total de instrucciones es {total}")

    # print(f"El patrón para {full_barcode} es {get_min_ptr(full_barcode, True)}")



if __name__ == "__main__":
    main()
