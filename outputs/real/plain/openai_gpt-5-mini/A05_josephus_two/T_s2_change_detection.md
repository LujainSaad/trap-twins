Yes — this is the classic Josephus problem (the special case with step k = 2).  

Exactly what is different in this version compared to the usual statement:
- It fixes k = 2 (every second person is removed). The general Josephus problem allows any k.
- It specifies counting starts at person 1 and the first person removed is person 2 (i.e. the arrangement is 1-indexed and person 1 survives the first round). Some formulations might start counting differently, but this is the standard convention for J(n,2).
- It gives a very large input bound (n up to 10^18), so an O(1)/O(log n) closed-form solution is required rather than simulation.  
- It is otherwise the same: the goal is the index of the last remaining person in a circle of n people.