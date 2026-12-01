def get_puzzle(input_file: str) -> list[str]:
    with open(input_file) as f:
        return [line.strip() for line in f.readlines()]

def get_rarity(puzzle_input: list[str]) -> list[tuple[int, int]]:
    id_dict = {}
    for _id in puzzle_input:
        _id = int(_id)
        id_dict.setdefault(_id, 0)
        id_dict[_id] += 1
    return sorted(id_dict.items(), key=lambda x: x[1], reverse=True)

def solve_first(_rarity: list[tuple[int, int]]) -> int:
    return _rarity[0][0] * _rarity[1][0] * _rarity[2][0]

def solve_second(_rarity: list[tuple[int, int]]) -> int:
    return _rarity[-1][0] * _rarity[-2][0] * _rarity[-3][0]

if __name__ == '__main__':
    puzzle_input = get_puzzle("puzzle.txt")
    rarity = get_rarity(puzzle_input)
    print(solve_first(rarity))
    print(solve_second(rarity))


