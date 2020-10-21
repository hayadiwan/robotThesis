#this file doesn't use L matrix but use weight matrix instead
#call weight matrix at topological_neigbors

#Import Robotarium Utilities
import numpy as np
from parser import *
import rps.robotarium as robotarium
from rps.utilities.transformations import *
from rps.utilities.graph import *
from rps.utilities.barrier_certificates import *
from rps.utilities.misc import *
from rps.utilities.controllers import *
from matrix import *

from pathlib import Path
import sys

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

class formation_control_copy:
    def __init__(self, inputFileName): 
        self.inputFileName = inputFileName


# if __name__ == '__main__':
#     print("here")
#     formation_control_copy(sys.argv[1])

def distance(source_xy, target_xy):
    # print(source_xy[0], " ", source_xy[1])
    # print(target_xy[0], " ", target_xy[1])

    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    # print(x_dist)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    # print(y_dist)
    distance = math.sqrt(x_dist+y_dist)
    return distance

if(len(sys.argv) == 4):
    filename = sys.argv[1]
    path = Path(sys.argv[3])
    iterations = int(sys.argv[2])
else:
    print("wrong number or arguments (expected filename, iterations, path to file)")
    sys.exit()


# Some gains for this experiment.  These aren't incredibly relevant.
d = 0.3
# ddiag = np.sqrt(5)*d
formation_control_gain = 10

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
# print(filename)
# weights = matrix(path, filename)
# print(weights)
#weights = matrix(filename)

# weights = np.array([
#    [0,          0, 0,          0],
#    [0.42749118, 0,          0.54545455, 0         ],
#    [0.5479118         , 0, 0,          0.42749118],
#    [0.54545455, 0,          0, 0]
# ]) # remove 2 diagonal edge => flexible

# weights = np.array([
#    [0,          0.42749118, 0.5479118,          0.54545455],
#    [0.42749118, 0,          0.54545455, 0         ],
#    [0.5479118         , 0.54545455, 0,          0.42749118],
#    [0.54545455, 0,          0.42749118, 0]
# ]) # rigid

weights = np.array([[0,        0,  0.4, 0.4, 0,         0], #1
    [0,  0,         0,         0, 0, 0], #2
   [0.4, 0,         0,        0.4, 0,       0        ], #4
   [0, 0.4, 0, 0,        0,         0], #5
   [0,         0.4, 0,        0,         0,         0.4], #3
   [0,         0.4, 0,         0.4, 0, 0      ] #6
]) # six vertex graph directed (edge 25)

# Experiment constants
# iterations = 100
N = len(weights[0])

initial_conditions = np.array([[1, 1, 0, 0, 1, 0],[0, 0, 0.5, -0.5, 0, 0.5],[0, 0, 0, 0, 0, 0]])

p = Parser(filename)

state = 0
# print(p.nodes_dict)

#Limit maximum linear speed of any robot
magnitude_limit = 0.15
desired_distance = 0.3

r = robotarium.Robotarium(number_of_robots=N, show_figure=True, initial_conditions=initial_conditions, sim_in_real_time=True)
# print(r.poses[0,:])
# print(r.poses[1,:])
# print(r.poses[2,:])
si_barrier_cert = create_single_integrator_barrier_certificate_with_boundary()
si_to_uni_dyn = create_si_to_uni_dynamics()

for k in range(iterations):
    # print(iterations)

    # r.poses[0, 0] = r.poses[0, 0] - 0.007

    # Get the poses of the robots
    x = r.get_poses()

    # Initialize a velocity vector
    dxi = np.zeros((2, N))

    for i in range(N):
        for j in topological_neighbors(weights, i):
            # Perform a weighted consensus to make the rectangular shape
            error = x[:2, j] - x[:2, i]
            dxi[:, i] += formation_control_gain*(np.power(np.linalg.norm(error), 2)- np.power(desired_distance, 2)) * error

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

rows, cols = (len(weights), len(weights)) 
endWeights = [[0 for i in range(cols)] for j in range(rows)]

for i in range (0, len(weights)):
    for j in range (0, len(weights)):
        if i != j:
            # endWeights[i][j] = distance([r.poses[i][i], r.poses[i+1][i]], [r.poses[i][j+1], r.poses[i+1][j+1]]) 
            endWeights[i][j] = distance([r.poses[0][i], r.poses[1][i]], [r.poses[0][j], r.poses[1][j]])

error = [[0 for i in range(cols)] for j in range(rows)]

for i in range (0, len(weights)):
    for j in range (0, len(weights)):
        if weights[i][j] != 0:
            error[i][j] = abs(weights[i][j] - endWeights[i][j])

for ind in endWeights:
    for c in ind:
        print(c,end = " ")
    print()

print()

for y in error:
    for x in y:
        print(x,end = " ")
    print()

print()

print("done with loop")
# print(weights)
#Call at end of script to print debug information and for your script to run on the Robotarium server properly
r.call_at_scripts_end()
