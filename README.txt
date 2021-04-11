File descriptions:

### robotThesis.sh ###
runs simulations through bash scripting

1. generates g number of graphs for some value of n vertices (graphyGraph.py)
2. generates random points for each vertex (3 different sets of random points generated for each directed graph) (generateRandStartingPoints.py)
3. create initial conditions (createInitialConditions.py)
4. draw graph in yEd
5. runs leader follower (move as a formation) (lf.py)
6. runs move together simulation (move into formation) (moveTogether.py)
7. calculates correct positions for each robot at each iteration (correctPos.py)
8. prints all data collected from simulation from each robot to one file for each statistic (i.e. writes average distance matrix for each directed graph onto one file)
9. each step above is done 3*g times (3 times for each of the 3 random positions generated)
10. runs resultCompilation.sh
11. runs fixDiameter.sh

### graphyGraph.py ###
generates all non-isomorphic persistent acyclic leader-follower graphs on n vertices

1. if n <= 4
      - generate all possible combinations of 2n-3 edges on n vertices
   else
      - use graphs generated for (n-1) and add all combos of new vertex to each graph generated for (n-1)
2. remove isomorphic graphs
3. direct all remaining graphs for each leader/co-leader edge
4. remove isomorphic directed graphs, remove directed graphs with cycles
5. print final list of persistent directed acyclic graphs (edges.csv)

### charts.py ###
creates charts for all directed graphs (correct position vs measured position)

1. reads in measured positions of each robot @ every iteration from lfPos.csv
2. reads in correct positions of each robot @ every iteration from correctPos.csv
3. stores all data from 1 and 2 into x/y lists
4. plots data from lists in step 3 to a chart (one for each robot) (i.e. robot0.png)

### convertToYed.py ###
creates yEd representation of a graph 

1. reads in adjacency matrix from corresponding initialCond file
2. reads in starting x/y coord for each robot
3. scales each x, y value (350 is just a chosen number since yEd is just for visual sake it can be anything)
4. adds each node to pyyed graph with x/y coord from step 3
5. adds edges to pyyed graph based on matrix from step 1
6. converts graph to networkx representation 
7. draws graph from part 6 into yEd

### generateRandStartingPoints.py ###
1. for each x/y for each of n vertices random coordinates are generated
2. spot 0 in each array holds a tighter range of random coordinates to ensure leader is in front
3. writes random points to file (randomPoints.csv)

### createInitialConditions.py ###
create initialCond file for each directed graph (contains initial starting positions, graph diameter, leader, co-leader, initial distance, initial x/y distances)

1. goes through edges.csv (file generated in graphyGraph.py)
2. for each set of edges in file:
    - sets up initial starting positions (using values in randomPoints.csv)
    - sets up initial directed matrix (calculates distances using starting position values)
    - calculates x/y differences between each pair of vertices and stores them in matrices
    - all initial conditions are outputted to a file with the following naming convention: 
      filename = "initialCond(" + str(self.N) + ")" + "(" + str(newGraph) + ")" + str(count) + "(" + self.counter + ")" + ".csv"
      - newGraph is which undirected graph we are on 
      - count is which directed graph we are one
      - counter is which random point set (1->3) we are on 

### lf.py ###
runs simulation where they move as a formation 

1. reads in initial conditions from files generated in createInitialConditions.py
2. reads in starting x/y coords and stores them in an array 
3. creates initial conditions for simulator 
4. reads in adjacency matrix from initialCond file
5. identifies leader from initialCond file
2. runs leader follower movement
3. keeps track of:
    - distance between all vertices (edge and non-edge) throughout movement
    - average distance between all vertices (edge and non-edge) throughout movement 
    - position of each robot at each iteration
4. outputs:
    - RMSE values for all distances (edge and non-edge) (distances.csv)
    - average distances values (edge and non-edge) (distances.csv)
    - % error for all distance vaalues (edge and non-edge) (distances.csv)
    - position of all vertices at each iteration (pos.csv)
    
### correctPos.py ###
calculate correct positions for each robot @ each iteration 

1. for every 2 pairs of iterations (i.e. iter0 & iter1, iter1 & iter2, ... iter(t-1) & iter(t)):
    - calculate correct position for all vertices except leader
      a. tx & tx for 3rd column of transformation matrix are calculated by taking new x/y coordinates of leader (i.e. tx = iter(t) leader x position)
      b. convert vectors from "previous" step to originate from origin
      c. calculate theta of leader/co-leader edge using dot product
      d. set up transformation matrix
      e. multiply transformation matrix by every xy coordinate pairing for all vertices excluding leader
      f. output correct positions for all vertices in correctPos.csv
      
### diameter.py ###
gets diameter/length/whatever of graph 

1. creates networkx graph with n vertices
2. reads in lines from initialCond file
3. reads in positions @ each iteration from lfPos.csv
4. identifies leader/co from step 2
5. initializes adjacency matrix from step 2
6. adds edges to networkx graph based on step 5
7. calculates how many H1 "moves" required to construct graph
      -- note: two vertices can be in 1 "move" if they can both be added given the existing edges
8. writes diameter to initialCond file 

### fixDiameter.sh ###
script to go through all initialCond files and calculate length/diameter/whatever and create charts

1. identify all initialCond folders in a n#/rand# directory 
2. in each initialCond folder:
      -- calculate length/diameter/whatever and write to initialCond file (diameter.py)
      -- create charts and store in initialCond folder (charts.py)

### resultCompilation.sh ###
script to identify best edge for each error statistic 

1. calls sortResults.py for rmseCorrect, errorDist, rmseDist

**runs at graph level, random point level, across random points level

### sortErrorResults.py ###
identifies which edge performs best for each error statistic (RMSE correct positions, RMSE distances, error distances)

1. identifies current error file
2. reads in lines of error file
3. reads in first error matrix 
4. checks to see if there is another error matrix, if so continue, otherwise stop 
5. identifies second matrix 
6. compares both matrices and counts number of times each performed better than the other
7. best edge from step 6 becomes first matrix 
8. read in next matrix 
9. write best edge matrix to file in directory one up from existing (i.e. if in n#/rand# then write to file in n# directory) 

### printErrorResults.py ###
prints the error statistics to output files for all directed edges under one graph

output files: averageDist_graph#.csv, errorDist_graph#.csv, rmseDist_graph#.csv, rmseCorrect_graph#.csv (graph# = graph1 or graph2 ...)

1. opens distances.csv and correctPos.csv
2. reads in initialCond data, data for distances at each iteration, correct postion for each robot at each iteration
3. identifies leader and co from initialCond file 
4. writes data to compiled files described above 

### nonRandomSimulations.py ###
1. for each x/y for each of n vertices coordinates generated based on where they would be in a standard polygon (i.e. n=4 is a square, n=5 is a pentagon, ...)
2. spot 0 in each array holds a tighter range of random coordinates to ensure leader is able to move to final destination in lf.py
3. writes points to file (polygonPoints.csv)

### moveTogether.py ###
runs simulation where they move into formation

1. runs move together simulation
2. when they're within 0.04 of their desired position stop

### averageRMSECompare.py ###
calculates one average RMSE/RMSD value and compares it 

Two analysis functions:
1. will write the averages of every valid simulation to a larger file (this file is ranked later)
2. tournament style ranks the RMSE/RMSD value and collects best starting edge from comparison set 

### bestIteration.py ###
compares iterations taken to complete path and ranks them tournament style

1. finds best starting edge (tournament style) and writes best edge to file

### conversionsAndIterations.sh ###
script that calls two files:

1. errorToRMSE.py --> to convert % error values to RMSE/RMSD values
2. writeIterToFile.py --> to retrieve iterations taken for each formation and write to file (values in output file are compared in bestIteration.py)

### diamVsRMSDCharts.py ###
creates charts for RMSE/RMSD vs. Diameter values (within each value of n) 

5 charts total created for each value of n:

1. rmseCorrect.png --> average rmse/rmsd value for the distance robot is from correct position 
2. rmse.png --> average rmse/rmsd value for correct distance constraint vs measured distance constraint (edge & non-edge)
3. rmseOnlyEdge.png --> same as rmse.png but only graph edges 
4. rmseError.png --> average rmse/rmsd value of % error measurements for correct distance constraint vs measured distance constraint (edge & non-edge)
5. rmseErrorOnlyEdge.png --> same as rmseError.png but only graph edges

### errorToRMSE.py ### 
reads distances @ each iteration (distances.csv) and calculates % error @ each iteration; % error then converted to rmse/rmsd values

outputs rmseError.csv with adjacency matrices of converted % error --> rmse/rmsd values in each _graph# folder

### rankResults.py ###
Goes through unsorted files (outputted by averageRMSECompare.py) with average rmse/rmsd values and sorts them in ascending order

output files end with "Ranking"

Sorts through 5 total error files that have values for 5 error statistics listed in diamVsRMSDCharts.py description above

### writeIterToFile.py ###
Goes through lfPos.csv and finds iterations taken for formation to finish path and outputs it to file (iterationsTaken.csv --> sorted in bestIterations.py)

### newResultComp.sh ###

1. calls averageRMSECompare.py to tourney style compare...
      - within undirected frameworks
      - across all undirected frameworks
      - across all random embeddings
2. calls bestIteration.py to do same as #1 but with iteration values
3. calls rankResults.py to rank all average rmse/rmsd values for the 5 error statistics listed under diamVsRMSDCharts.py description above

### aggregateCarts.py ###
performs same functionality as diamVsRMSDCharts.py but outputs 5 graphs across all values of n (aggregate comparison)

### makeLists.py ###
calculates average rmsd values for each valid simulation and writes them to "List.csv" files 

### getSpreadsheetValues.py ###
splits values up by embedding and places average %error/RMSD values in table format (diameter vs. value of n)
- basically to put in spreadsheet easier

### rankAndMove.sh ###
script that puts all average %error/RMSD values in lists, ranks them, and sorts them into correct folders
