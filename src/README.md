Task 3:
The greedy policy is an active hazard to the robot, casuing it to careen into the stage hazard 95% of the time. Because the first option in the descision chain is east, it smashes into the bottom left corner, then moves upwards into the hazard nearly every time. If it had been set to prioritize north, it would have performed better - though only on this specific grid.

Task 4:
The agent avoids the hazard conistanty despite the discount factor. This is due to the size of the grid, as the threat is close enough that even at low discount factors, the agent still 'sees' it. Increased discount factors do improve the performance, with increades goal rates and reward.

Task 5:
Forcing the agent leftwards with a hazard at (2,3) causes it to take a suboptimal path (left two, then up two, then left again) past the hazard at (4,2). We see this reflected in the goal/hazard percentages, with the hazard hit percentage jumping from 0.018 to 0.144. This increase is due to the agent drifting rightwards into the (4,2) hazard once it reaches (3,2). I would have expected the hazard rate to be closer to 10%. The (2,3) hazard shouldn't pose too much of a threat, other than the change in routing. Once the agent reaches (3,3), it will attempt to go left. The only tiles it can drift to are (3,2), down and (3,3), up.