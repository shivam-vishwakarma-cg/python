# # What Happens With Too Many Nested Recursive Calls

# Each recursive call adds a new stack frame (storing local variables, parameters, and the return address) onto the call stack. If recursion goes too deep without reaching a base case—or requires more frames than the environment allows—the call stack can exhaust its allotted memory or hit a recursion limit, causing the program to crash or fail.

# # Python Error

# In Python, exceeding the maximum recursion depth raises a RecursionError (specifically, RecursionError: maximum recursion depth exceeded).

# # Why a Loop Is Better for a Large Counting Task
    
# A loop uses a constant amount of memory (O(1) space) because it updates a single counter variable in place rather than allocating a new call-stack frame for every iteration. For a very large count, a loop avoids call-stack overhead and recursion-depth limits.