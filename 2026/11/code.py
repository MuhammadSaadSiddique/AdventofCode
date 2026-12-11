import re

# Paste your logistics software program instructions as a multi-line string here:
instructions_text = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

def run_logistics_software(program_str, start_val=2026):
    acc = start_val
    lines = [line.strip() for line in program_str.strip().split('\n') if line.strip()]
    
    for line in lines:
        # Check if there is a condition
        condition_match = re.search(r"if acc\s*([<>])\s*(-?\d+)", line)
        should_execute = True
        
        if condition_match:
            op, limit_val = condition_match.group(1), int(condition_match.group(2))
            if op == '<':
                should_execute = (acc < limit_val)
            elif op == '>':
                should_execute = (acc > limit_val)
            # Strip condition for easier parsing
            action_part = line.split(" if ")[0].strip()
        else:
            action_part = line
            
        if should_execute:
            if "acc +" in action_part:
                # format: acc = acc + X
                val = int(action_part.split("acc +")[-1].strip())
                acc = acc + val
            elif "- acc" in action_part:
                # format: acc = X - acc (where X can be positive or negative)
                match = re.search(r"acc\s*=\s*(-?\d+)\s*-\s*acc", action_part)
                if match:
                    val = int(match.group(1))
                    acc = val - acc
                
    return acc
import re

def solve_part2(program_str, target_val=2026):
    lines = [line.strip() for line in program_str.strip().split('\n') if line.strip()]
    # We will process the steps in reverse order.
    # To do this cleanly, we can represent the state as a set of disjoint intervals of possible acc values.
    # Since the operations are linear transformations (acc -> acc + V or acc -> V - acc), 
    # intervals map to intervals. 
    # Let's define an interval as [start, end] inclusive.
    intervals = [(target_val, target_val)]
    
    # Helper to check if a condition is met
    def satisfies_cond(val, op, limit):
        if op == '<':
            return val < limit
        elif op == '>':
            return val > limit
        return True

    # We trace backwards from the last line to the first line
    for line in reversed(lines):
        # Parse current instruction
        condition_match = re.search(r"if acc\s*([<>])\s*(-?\d+)", line)
        op, limit_val = None, None
        if condition_match:
            op, limit_val = condition_match.group(1), int(condition_match.group(2))
            action_part = line.split(" if ")[0].strip()
        else:
            action_part = line
            
        # Parse the transformation operation
        is_add = "acc +" in action_part
        if is_add:
            val = int(action_part.split("acc +")[-1].strip())
        else:
            match = re.search(r"acc\s*=\s*(-?\d+)\s*-\s*acc", action_part)
            val = int(match.group(1))
            
        next_intervals = []
        
        # For each interval [L, R] after this step, find what previous values could map to it.
        # There are two paths to explore because of the conditional statement:
        # Path A: The condition was met, so the operation was applied.
        # Path B: The condition was not met, so the operation was not applied.
        
        for L, R in intervals:
            # Case A: Operation WAS applied. This means the PREVIOUS accumulator 'prev' must satisfy:
            # 1. The condition (if any)
            # 2. Map into [L, R] under the action.
            # Let's find the range of 'prev' that maps into [L, R] under the action.
            # If action is acc = acc + val -> prev = acc - val
            # If action is acc = val - acc -> prev = val - acc
            if is_add:
                prev_L, prev_R = L - val, R - val
            else:
                # For subtraction, order flips if we map [L, R]
                # prev = val - acc -> if acc is in [L, R], prev is in [val - R, val - L]
                prev_L, prev_R = val - R, val - L
                
            # Now restrict [prev_L, prev_R] by the condition
            if op is not None:
                if op == '<':
                    # prev < limit_val
                    prev_L_cond = prev_L
                    prev_R_cond = min(prev_R, limit_val - 1)
                elif op == '>':
                    # prev > limit_val
                    prev_L_cond = max(prev_L, limit_val + 1)
                    prev_R_cond = prev_R
            else:
                prev_L_cond, prev_R_cond = prev_L, prev_R
                
            if prev_L_cond <= prev_R_cond:
                next_intervals.append((prev_L_cond, prev_R_cond))
                
            # Case B: Operation WAS NOT applied. This can only happen if there is a condition.
            # This means the PREVIOUS accumulator 'prev' must satisfy:
            # 1. The condition was NOT met
            # 2. 'prev' is already in [L, R]
            if op is not None:
                if op == '<':
                    # condition not met: prev >= limit_val
                    prev_L_cond = max(L, limit_val)
                    prev_R_cond = R
                elif op == '>':
                    # condition not met: prev <= limit_val
                    prev_L_cond = L
                    prev_R_cond = min(R, limit_val)
                    
                if prev_L_cond <= prev_R_cond:
                    next_intervals.append((prev_L_cond, prev_R_cond))
            else:
                # If there is no condition, the action is always applied, so no Path B exists.
                pass
                
        # Simplify and merge intervals to keep them disjoint
        next_intervals.sort()
        merged = []
        for cur_L, cur_R in next_intervals:
            if not merged:
                merged.append([cur_L, cur_R])
            else:
                last_L, last_R = merged[-1]
                if cur_L <= last_R + 1:
                    merged[-1][1] = max(last_R, cur_R)
                else:
                    merged.append([cur_L, cur_R])
        intervals = [(item[0], item[1]) for item in merged]
        
    # Calculate total size of all intervals
    total_ids = sum(R - L + 1 for L, R in intervals)
    return total_ids, intervals


result = run_logistics_software(input)
print("Final Location ID Part1:", result)


total_count, valid_intervals = solve_part2(input)
print("Total Location IDs producing 2026:", total_count)
print("Valid Intervals:", valid_intervals)
