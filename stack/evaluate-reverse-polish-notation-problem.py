"""
LeetCode #150 - Evaluate Reverse Polish Notation
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/evaluate-reverse-polish-notation/

QUESTION:
    Evaluate the value of an arithmetic expression in Reverse Polish Notation.
"""

def eval_rpn_stack(tokens: list[str]) -> int:
    """
    Stack evaluation

    Args:
        tokens: List of Reverse Polish Notation tokens.

    Returns:
        Integer result for the problem.
    """
    stack = []  # Operand stack
    ops = {"+", "-", "*", "/"}  # Operators
    for token in tokens:  # Left to right
        if token not in ops:  # Number
            stack.append(int(token))  # Push operand
        else:  # Apply operator to top two
            b, a = stack.pop(), stack.pop()  # Note order for - and /
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # Truncate toward zero
    return stack[0]  # Final result


# Best solution alias — used when this file is run directly
eval_rpn = eval_rpn_stack

if __name__ == "__main__":
    print("Running BEST solution: eval_rpn_stack\n")
    tests = [(["2","1","+", "3","*"], 9), (["4","13","5","/","+"], 6)]
    for tokens, expected in tests:
        result = eval_rpn(tokens)
        status = "PASS" if result == expected else "FAIL"
        print(f"  tokens={tokens} -> {result}  [{status}]")
