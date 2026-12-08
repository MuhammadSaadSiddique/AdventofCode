def solve_part1(seed: str, start: int, length: int) -> str:
    s = seed
    target_len = start - 1 + length
    step = 1
    
    while len(s) < target_len:
        # 1-indexed Nth letter of length N -> 0-indexed [step-1 : 2*step - 1]
        chunk = s[step - 1 : 2 * step - 1]
        s += chunk[::-1]
        step += 1
        
    return s[start - 1 : start - 1 + length]
  import math

def get_char_at(seed: str, pos: int) -> str:
    """Finds the character at 1-indexed position `pos` without building the string."""
    L0 = len(seed)
    
    while pos > L0:
        # Find step N such that L_{N-1} < pos <= L_N
        diff = pos - L0
        n = math.isqrt(2 * diff)
        while n * (n + 1) // 2 < diff:
            n += 1
            
        prev_len = L0 + (n - 1) * n // 2
        offset = pos - (prev_len + 1)
        
        # Map reversed appended character back to its source index in step N
        pos = (2 * n - 1) - offset
        
    return seed[pos - 1]

def solve_part2(seed: str, start: int, length: int) -> str:
    actual_start = start + 100_000_000_000_000
    return "".join(get_char_at(seed, actual_start + i) for i in range(length))

# Verify with the prompt's example
print("Part 1: "+solve_part1("vfdshmpk", 1666, 16))  # dceacbed
print("Part 2: "+solve_part2("vfdshmpk", 100000000000061, 16))  # edebcaac
