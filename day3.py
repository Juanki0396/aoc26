from typing import Iterable
from aoc26.args import load_args
import dataclasses

DEBUG = False
def debug(msg: str) -> None:
    if not DEBUG: return None
    print(f"DEBUG: {msg}")

@dataclasses.dataclass
class Forest():
    data: str
    size: int

    def _get_idx(self, x: int, y: int) -> int:
        if x >= self.size or y >= self.size:
            debug(f"_get_idx({x},{y}) data_len = {len(self.data)} ---> INVALID IDX")
            return -1
        idx = x * self.size + y
        debug(f"_get_idx({x},{y}) data_len = {len(self.data)} ---> idx = {idx}")
        return idx

    def get_subforest(self, x: int, y: int, size: int) -> Forest | None:
        debug(f"get_subforest({x},{y},{size})")
        first_idx = self._get_idx(x,y)
        last_idx = self._get_idx(x + size - 1,y + size - 1)
        if first_idx == -1 or last_idx == -1:
            debug(f"get_subforest({x},{y},{size}) --> NOT VALID")
            return None
        result = ""
        for row in range(size):
            row_start_idx = self._get_idx(x + row, y)
            row_end_idx = self._get_idx(x + row, y + size - 1)
            result += self.data[row_start_idx:row_end_idx + 1]
        debug(f"get_subforest({x},{y},{size}) --> data len = {len(result)}")
        return Forest(result ,size)

    def is_square(self) -> bool:
        debug(f"is_square() data_len = {len(self.data)}")
        corners = [ 
            self._get_idx(0,0),
            self._get_idx(0,self.size - 1),
            self._get_idx(self.size - 1,0),
            self._get_idx(self.size - 1,self.size - 1)
        ]
        for c in corners:
            if self.data[c] != "#":
                return False
        return True

    def get_all_subforest(self, size: int) -> Iterable[Forest]:
        debug(f"get_all_subforest({size}) data_len = {len(self.data)}")
        for x in range(0, self.size):
            for y in range(0, self.size):
                forest = self.get_subforest(x,y,size)
                if forest is None: break
                yield forest


def main() -> None:
    args = load_args("Day3")
    forest = None

    with open(args["input"], "r") as file:
        data = ""
        size = 0
        for line in file:
            line = line.strip()
            if size == 0:
                size = len(line)
            data += line
        forest = Forest(data, size)
        
    count = 0
    for s in range(2,forest.size + 1):
        for i, f in enumerate(forest.get_all_subforest(s)):
            is_square = f.is_square()
            if is_square: count += 1
            debug(f"Forest({s},{i}) is square: {is_square}")

    print(f"Total squares: {count}")

if __name__ == "__main__":
    main()
