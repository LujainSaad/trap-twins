This problem matches the well-known "Activity Selection Problem". 

Here are the differences between this version and the well-known one:

1. **Objective**: In the classic Activity Selection Problem, the goal is to select the maximum number of activities that do not conflict with each other. In this version, the goal is to select a set of non-conflicting activities that maximize the total payment.
2. **Activity representation**: In the classic problem, each activity is represented by a start time and an end time. In this version, each activity (or request) is represented by a start time, an end time, and a payment value.
3. **Optimization criterion**: The classic problem optimizes for the number of activities, while this version optimizes for the total payment of the selected activities.

The problem-solving approach, however, remains similar: sorting the activities by their end times and then using dynamic programming to select the optimal set of non-conflicting activities.