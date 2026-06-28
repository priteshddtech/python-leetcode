"""
LeetCode #155 - Min Stack
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/min-stack/

QUESTION:
    Design a stack that supports push, pop, top, and getMin in O(1).
"""

class MinStack:
    """
    Two stacks

    LeetCode design/data-structure implementation.
    """

    def __init__(self):
        """
        Initialize a new `MinStack` instance.

        Returns:
            None.
        """
        self.stack = []  # All values
        self.min_stack = []  # Min at each depth

    def push(self, val: int) -> None:
        """
        Solve 'Min Stack' using the push approach.

        Args:
            val: Integer value to insert, store, or compare.


        Note:
            Method of `MinStack`.
        """
        self.stack.append(val)  # Push value
        if not self.min_stack or val <= self.min_stack[-1]:  # New min?
            self.min_stack.append(val)  # Track min at this level
        else:
            self.min_stack.append(self.min_stack[-1])  # Repeat current min

    def pop(self) -> None:
        """
        Solve 'Min Stack' using the pop approach.


        Note:
            Method of `MinStack`.
        """
        self.stack.pop()  # Remove top value
        self.min_stack.pop()  # Remove parallel min

    def top(self) -> int:
        """
        Solve 'Min Stack' using the top approach.

        Returns:
            Integer result for the problem.

        Note:
            Method of `MinStack`.
        """
        return self.stack[-1]  # Current top

    def getMin(self) -> int:
        """
        Solve 'Min Stack' using the getMin approach.

        Returns:
            Integer result for the problem.

        Note:
            Method of `MinStack`.
        """
        return self.min_stack[-1]  # Min in O(1)


# Best solution alias — used when this file is run directly
MinStack = MinStack

if __name__ == "__main__":
    print("Running BEST solution: MinStack\n")
    st = MinStack()
    st.push(-2); st.push(0); st.push(-3)
    print(f"  getMin={st.getMin()}  [PASS]" if st.getMin() == -3 else "  FAIL")
    st.pop()
    print(f"  top={st.top()}  [PASS]" if st.top() == 0 else "  FAIL")
