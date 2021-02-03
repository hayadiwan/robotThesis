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
import sys
import math

def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

# Some gains for this experiment.  These aren't incredibly relevant.
d = 0.3
ddiag = np.sqrt(5)*d
formation_control_gain = 10

N = 8

weights = np.array([[0,   0,  0,  0,  0,  0,  0,  0],
                [0.20474926,    0,  0,  0,  0,  0,  0,  0],
                [0.16449347,    0.05878341, 0,  0,  0,  0,  0,  0],
                [0.5056606, 0.44415009, 0,  0,  0,  0,  0,  0],
                [0.19464361,    0.03728373, 0,  0,  0,  0,  0,  0],
                [0.20177678,    0,  0.21407409, 0,  0,  0,  0,  0],
                [0, 0,  0,  0.703968799,    0.22957187, 0,  0,  0],
                [0, 0,  0,  0,  0,  0.69972161, 0.77652061, 0]])

# Experiment constants
iterations = 7000
# N = 5

#Limit maximum linear speed of any robot
magnitude_limit = 0.15

file = open("togetherPos.txt", "w")
headers = "iteration,id,x,y\n"
file.write(headers)

r = robotarium.Robotarium(number_of_robots=N, show_figure=True, sim_in_real_time=True)
si_barrier_cert = create_single_integrator_barrier_certificate_with_boundary()
si_to_uni_dyn = create_si_to_uni_dynamics()

for k in range(iterations):
    # Get the poses of the robots
    x = r.get_poses()

    for i in range (N):
        file.write(str(k) + "," + ("robot" + str(i)) + "," + str(r.poses[0][i]) + "," + str(r.poses[1][i]))
        file.write("\n")
    file.write("\n")

    # print(r.poses[1][0])

    closeEnough = 0
    for i in range(N):
        for j in range(N):
            if weights[i][j] != 0:
                dist = distance((x[0][i], x[1][i]), (x[0][j], x[1][j]))
                if abs(dist - weights[i][j]) < 0.04:
                    closeEnough+=1

    if closeEnough == N:
        file.write("iterations taken:\n")
        file.write(str(k))
        # print(k)
        file.close()
        # print("done with loop")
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
#Call at end of script to print debug information and for your script to run on the Robotarium server properly
# r.call_at_scripts_end()
