


# Big O

Time complexity. Not measured in time, but the number of operations it takes to run.

Space complexity: 


Omega: Best case scenario
Theta: Average case
Omicron (big O): Worst case


O(n): proprotional. i.e. linear. e.g., simple for-loop print. For this, constants are dropped. i.e., no O(2n). Thats just O(n)

O(n^2): e.g., a for-loop inside a for-loop.

Simplifcation rule: drop non-dominates. e.g., O(n^2+n) should just be O(n^2)

O(1): constant time. e.g., def add(n): n+n

O(log n): Divide and conquer. e.g., sequentially cutting in half.

O(n log n): most efficient general sorting algorithms.


Different terms for inputs: Lets say a function takes two different params. Each are individually O(n). Then, the full function is O(a+b). Cannot drop constants in this case because you cannot call both A=n and B=n if not A=B.


Big O of lists:
* Removing or adding to end, is O(1) because no re-indexing.
* Removing or adding to not end, is O(n), because there is re-reindexing.


# Classes

Constructor: __init__

If it has "self" then it is related to method within a class.

Methods are the functions within a class.

Integres are immutable. They will be created in memory and stored there. No matter if the pointer is changed, the id() will be the same for the integer.

Dictioners are mutable. You can change the dictionary value in the memory.

If dictioners are moved to point to different values, then a stray definition in memory may not have anything pointing to it. Python removes this by "garbage collection".

# Linked Lists

Lists are next to each other in memory.

Linked lists are not necessarily next to each other in memory. But then are connected to each other, so they can still be found.

Node = value + pointer

A linked list is essentially just a nested set of nodes. So e.g., ´head["next"]["next"]´.


