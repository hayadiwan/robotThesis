#this file doesn't use L matrix but use weight matrix instead
#call weight matrix at topological_neigbors

#Import Robotarium Utilities
import numpy as np
import rps.robotarium as robotarium
from rps.utilities.transformations import *
from rps.utilities.graph import *
from rps.utilities.barrier_certificates import *
from rps.utilities.misc import *
from rps.utilities.controllers import *
from toMatrix import *
import sys
import math

def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

# Array representing the geometric distances betwen the agents.  In this case,
# the agents try to form a Rectangle
'''
L = np.array([
    [3, -10, 0, -1, 0, -1],
    [-10, 3, -1, 0, -1, 0],
    [0, -1, 3, -1, 0, -1],
    [-1, 0 , -1, 3, -1, 0],
    [0, -1, 0, -1, 3, -1],
    [-1, 0, -1, 0, -1, 3]
])
'''

# Some gains for this experiment.  These aren't incredibly relevant.
d = 0.3
ddiag = np.sqrt(5)*d
formation_control_gain = 10

N = int(sys.argv[1])

# Weight matrix to control inter-agent distances
'''
weights = np.array([
    [0, d, 0, d, 0, ddiag],
    [0, 0, d, 0, d, 0],
    [0, 0, 0, ddiag, 0, d],
    [0, 0, 0, 0, d, 0],
    [0, 0, 0, 0, 0, d],
    [0, 0, 0, 0, 0, 0]
])
'''
# weights = matrix('five_matrix.csv')

rows, cols = (N, N) 
weights = [[0 for i in range(cols)] for j in range(rows)]

with open(sys.argv[2]) as f:
    # print(sys.argv[2])
    content = f.readlines()
# you may also want to remove whitespace characters like `\n` at the end of each line
content = [x.strip() for x in content] 

startingIndex = len(content) - N

tempIndex = 0
for i in range (startingIndex, len(content)):
    tempM = content[i].split(",")
    # print(tempM)
    for j in range (N):
        weights[tempIndex][j] = float(tempM[j]) 
    tempIndex+=1

weights = np.array(weights)

# Experiment constants
iterations = 800

#Limit maximum linear speed of any robot
magnitude_limit = 0.15

file = open("togetherPos.csv", "w")
headers = "iteration,id,x,y\n"
file.write(headers)

r = robotarium.Robotarium(number_of_robots=N, show_figure=False, sim_in_real_time=True)
si_barrier_cert = create_single_integrator_barrier_certificate_with_boundary()
si_to_uni_dyn = create_si_to_uni_dynamics()

for k in range(iterations):
    x = r.get_poses()

    #write position of each robot to file
    for i in range (N):
        file.write(str(k) + "," + ("robot" + str(i)) + "," + str(x[0][i]) + "," + str(x[1][i]))
        file.write("\n")
    file.write("\n")

    #if distance from robotA to robotB is within 0.04 of desired distance increase countEnough
    closeEnough = 0
    for i in range(N):
        for j in range(N):
            if weights[i][j] != 0:
                dist = distance((x[0][i], x[1][i]), (x[0][j], x[1][j]))
                if abs(dist - weights[i][j]) < 0.04:
                    closeEnough+=1

    #if all robots are close enough to desired constraints end the simulation
    if closeEnough == N:
        file.write("iterations taken:\n")
        file.write(str(k))
        file.close()
        fileDone = open("done.txt", "w")
        fileDone.write("done")
        r.call_at_scripts_end()
        exit(0)

    # Initialize a velocity vector
    dxi = np.zeros((2, N))

    for i in range(N):
        for j in topological_neighbors(weights, i):
            # Perform a weighted consensus to make the rectangular shape
            error = x[:2, j] - x[:2, i]
            dxi[:, i] += formation_control_gain*(np.power(np.linalg.norm(error), 2)- np.power(weights[i, j], 2)) * error

    #Keep single integrator control vectors under specified magnitude
    # Threshold control inputs
    norms = np.linalg.norm(dxi, 2, 0)
    idxs_to_normalize = (norms > magnitude_limit)
    dxi[:, idxs_to_normalize] *= magnitude_limit/norms[idxs_to_normalize]

    # Make sure that the robots don't collide
    dxi = si_barrier_cert(dxi, x[:2, :])

    # Transform the single-integrator dynamcis to unicycle dynamics
    dxu = si_to_uni_dyn(dxi, x)

    # Set the velocities of the robots
    r.set_velocities(np.arange(N), dxu)
    # Iterate the simulation
    r.step()
file.write("iterations taken:\n")
file.write(str(iterations))
file.close()
fileDone = open("done.txt", "w")
fileDone.write("done")
fileDone.close()
print("done with loop")
r.call_at_scripts_end()
#Call at end of script to print debug information and for your script to run on the Robotarium server properly
# r.call_at_scripts_end()
