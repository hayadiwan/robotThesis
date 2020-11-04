File descriptions:

### robotThesis.sh ###
runs simulations through bash scripting

Process:
1. generates g number of graphs for some value of n vertices (graphyGraph.py)
2. generates random points for each vertex (3 different sets of random points generated for each directed graph)
3. create initial conditions (createInitialConditions.py)
4. runs leader follower (move as a formation) (lf.py)
5. calculated final positions for each of the positions printed in leader follower file (finalCorrectPos.py)
6. each step above is done 3*g times (3 times for each of the 3 random positions generated)
