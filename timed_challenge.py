# Pick one question from timed_challenge.txt
# Paste the question as a comment below
"""
2. Running Total with Reset
Track a running total of values. If a negative number is added, reset the total to 0.
Input: [5, 7, -1, 3, 2]
Output: [5, 12, 0, 3, 5]
"""
# Set a timer for 30 minutes and complete the question!


def runningtotal(values):
    total = 0
    result = []
    for v in values:
        if v < 0:
            total = 0
        else:
            total += v
        result.append(total)
    return result

print(runningtotal([5, 7, -1, 3, 2]))

"""
1. What structure you chose and why
This is just a list that we are appending to, as we just need to keep track of the running total at each step. A list works well for this as append is already a given feature in python, and no other code is needed. Other than that we only have to check if values are negative, which is pretty straight forward to do with a print statement, checking each value of the input list.

2. How the time limit shaped your decision
The time limit didn't really shape my decision, as this problem had a pretty obvious solution to me. Storing them in a list is probably not the absolute most efficient way, but it is likely the most "readable to efficient" trade-off.

3. What trade-offs or compromises you made under time pressure
I am not quite sure what the more efficient solutions are, but I am very confident that there are more efficient solutions, although this is the most obvious and readable solution to me. I could have tried to test and brainstorm for more efficient solutions, but with the time limit included, and no outside help. This seemed like the best trade off between efficiency and readability for this level of a timed practice problem.

"""