'''
TODO: UPDATE DESCRIPTION

 Sean Wilson
 10/2019
'''

#Import Robotarium Utilities
import rps.robotarium as robotarium
from rps.utilities.transformations import *
from rps.utilities.graph import *
from rps.utilities.barrier_certificates import *
from rps.utilities.misc import *
from rps.utilities.controllers import *

#Other Imports
import numpy as np
import sys
import math
from matrix import *

def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

def distanceMatrix(endWeights, poses):
	for i in range(0, len(currentDistance)):
		for j in range(0, len(currentDistance)):
			if i != j:
				dist = distance([poses[0][i], poses[1][i]], [poses[0][j], poses[1][j]])
				endWeights[i][j] = dist
				average[i][j] = dist + average[i][j]

	return endWeights

def positions(positions, poses):
	for i in range(0, len(currentDistance)):
		for j in range(0, len(currentDistance)):
			if i != j:
				positions[i][j] = [[poses[0][i], poses[1][i]]]

	return positions

def countNotCalculated(listX):
	countNot = 0

	for i in range (len(listX)):
		if listX[i] == 6:
			countNot+=1

	return countNot

# Experiment Constants
iterations = 1000 #Run the simulation/experiment for 5000 steps (5000*0.033 ~= 2min 45sec)
N=int(sys.argv[1]) #Number of robots to use, this must stay 4 unless the Laplacian is changed.

waypoints = np.array([[0.8],[-0.8]]) #Waypoints the leader moves to.
close_enough = 0.03; #How close the leader must get to the waypoint to move to the next one.

#START FILE READ NEW
rows, cols = (N, N) 
L = [[0 for i in range(cols)] for j in range(rows)]
startingXDist = [[0 for i in range(cols)] for j in range(rows)]
startingYDist = [[0 for i in range(cols)] for j in range(rows)]

with open('/Volumes/GoogleDrive/Shared drives/Multi-Robotics Research/Parser/initialCond.csv') as f:
    content = f.readlines()
# you may also want to remove whitespace characters like `\n` at the end of each line
content = [x.strip() for x in content] 

tempX = content[1].split(",")
tempY = content[3].split(",")
xInit = []
yInit = []

#initialize starting x/y-coord
for i in range (N):
	xInit.append(float(tempX[i]))
	yInit.append(float(tempY[i]))

startXinFile = 5 + N

#initialze starting x distances
tempIndex = 0
for i in range (5, startXinFile):
	tempM = content[i].split(",")
	for j in range (N):
		startingXDist[tempIndex][j] = float(tempM[j]) 
	tempIndex+=1

startYinFile = startXinFile + 2

#initialze starting y distances
tempIndex = 0
for i in range (startYinFile, startYinFile+N):
	tempM = content[i].split(",")
	for j in range (N):
		startingYDist[tempIndex][j] = float(tempM[j]) 
	tempIndex+=1

startLinFile = startYinFile + N + 2

#initialze starting distances
tempIndex = 0
for i in range (startLinFile, startLinFile+N):
	tempM = content[i].split(",")
	for j in range (N):
		L[tempIndex][j] = float(tempM[j]) 
	tempIndex+=1
#END FILE READ NEW

L = np.array(L)

# For computational/memory reasons, initialize the velocity vector
dxi = np.zeros((2,N))

#Initialize leader state
state = 0

#Limit maximum linear speed of any robot
magnitude_limit = 0.15

# Create gains for our formation control algorithm
formation_control_gain = 10
desired_distance = 0.3

# Initial Conditions to Avoid Barrier Use in the Beginning.
initial_conditions = np.array([xInit, yInit,[0, 0, 0]])

# Instantiate the Robotarium object with these parameters
r = robotarium.Robotarium(number_of_robots=N, show_figure=True, initial_conditions=initial_conditions, sim_in_real_time=True)

# Grab Robotarium tools to do simgle-integrator to unicycle conversions and collision avoidance
# Single-integrator -> unicycle dynamics mapping
_,uni_to_si_states = create_si_to_uni_mapping()
si_to_uni_dyn = create_si_to_uni_dynamics()
# Single-integrator barrier certificates
si_barrier_cert = create_single_integrator_barrier_certificate_with_boundary()
# Single-integrator position controller
leader_controller = create_si_position_controller(velocity_magnitude_limit=0.1)

rows, cols = (len(L), len(L)) 
endWeights = [[0 for i in range(cols)] for j in range(rows)]
positions = [[0 for i in range(cols)] for j in range(rows)]
errors = [[0 for i in range(cols)] for j in range(rows)]
currentDistance = [[0 for i in range(cols)] for j in range(rows)]
average = np.zeros([rows, cols], dtype = float)
avgCorrect = np.zeros(len(L))

leader = 0
co_leader = 0

for i in range (rows):
	coCount = 0
	for j in range (cols):
		if L[i][j] == 0:
			coCount+=1
	if coCount == len(L):
		print("leader")
		leader = i
	elif coCount == (len(L)-1):
		co_leader = i

#END NEW 

fileDist = open("distances.csv", "w")
filePos = open("pos.csv", "w")
fileCorrect = open("correct.csv", "w")

fileCorrect.write("iteration" + ",")
for i in range (len(L)):
	fileCorrect.write(str(i) + ", ")

fileCorrect.write("\n")

for t in range(iterations):
	endWeights = distanceMatrix(endWeights, r.poses)
	# print(average)
	positions = distanceMatrix(positions, r.poses)

	#NEW
	fromCorrect = np.zeros(len(L))
	correctPosX = np.zeros(len(L))
	correctPosY = np.zeros(len(L))

	for i in range (len(correctPosY)):
		correctPosX[i] = 6
		correctPosY[i] = 6

	#co-leader case
	xL = r.poses[0][leader]
	yL = r.poses[1][leader]

	# print(r.poses[0][leader])

	correctPosX[leader] = xL
	correctPosY[leader] = yL

	correctPosX[co_leader] = xL + startingXDist[co_leader][leader]
	correctPosY[co_leader] = yL + startingYDist[co_leader][leader]

	fromCorrect[co_leader] = distance([r.poses[0][co_leader], r.poses[1][co_leader]], [correctPosX[co_leader], correctPosY[co_leader]])
	avgCorrect[co_leader]+=fromCorrect[co_leader]

	#start follower case here (maybe create a diff recursive method? or a while loop?)
	while countNotCalculated(correctPosX) != 0:
		for i in range (len(correctPosX)):
			if correctPosX[i] == 6:
				for j in range (len(L)):
					if L[i][j] != 0 and correctPosX[j] != 6 and correctPosX[i] == 6:
						correctPosX[i] = correctPosX[j] + startingXDist[i][j]
						correctPosY[i] = correctPosY[j] + startingYDist[i][j]

						fromCorrect[i] = distance([r.poses[0][i], r.poses[1][i]], [correctPosX[i], correctPosY[i]])
						avgCorrect[i]+=fromCorrect[i]

	fileCorrect.write(str(t) + ",")
	for i in range (len(fromCorrect)):
		# print(fromCorrect[i])
		fileCorrect.write(str(fromCorrect[i]) + ", ")

	fileCorrect.write("\n")

	#END NEW

	headers = "iteration,id,distances\n"
	fileDist.write(headers)

	index = 0
	for ind in endWeights:
		# fileDist.write("robot" + str(index))
		tempStr = ""
		for c in ind:
			tempStr+=(str(c) + ", ")
		index+=1
		
		fileDist.write(str(t) + "," + ("robot" + str(index)) + "," + tempStr)
		fileDist.write("\n")
	fileDist.write("\n")

	# Get the most recent pose information from the Robotarium. The time delay is
	# approximately 0.033s
	x = r.get_poses()
	xi = uni_to_si_states(x)

	headers = "iteration,id,x,y\n"
	filePos.write(headers)

	for i in range (N):
		filePos.write(str(t) + "," + ("robot" + str(i)) + "," + str(r.poses[0][i]) + "," + str(r.poses[1][i]))

		filePos.write("\n")
	filePos.write("\n")

	#Followers
	for i in range(1,N):
		# Zero velocities and get the topological neighbors of agent i
		dxi[:,[i]]=np.zeros((2,1))
		neighbors = topological_neighbors(L,i)

		for j in neighbors:
			dxi[:,[i]] += formation_control_gain*(np.power(np.linalg.norm(x[:2,[j]]-x[:2,[i]]), 2)-np.power(desired_distance, 2))*(x[:2,[j]]-x[:2,[i]])

	#Leader
	waypoint = waypoints[:,state].reshape((2,1))

	# average = 0
	count = 0

	dxi[:,[leader]] = leader_controller(x[:2,[leader]], waypoint)
	if np.linalg.norm(x[:2,[leader]] - waypoint) < close_enough:
		for i in range (len(average)):
			for j in range (len(average)):
				if i != j:
					average[i][j] = average[i][j] / t

		fileDist.write("average: ")
		fileDist.write("\n")
	
		for ind in average:
			for c in ind:
				fileDist.write(str(c) + ",")
			fileDist.write("\n")
		fileDist.write("\n")

		fileCorrect.write("average distance from correct\n")
		for i in range (len(avgCorrect)):
			avgCorrect[i] = avgCorrect[i] / t
			fileCorrect.write(str(avgCorrect[i]) + ",")

		state = (state + 1)%4

	#Keep single integrator control vectors under specified magnitude
	# Threshold control inputs
	norms = np.linalg.norm(dxi, 2, 0)
	idxs_to_normalize = (norms > magnitude_limit)
	dxi[:, idxs_to_normalize] *= magnitude_limit/norms[idxs_to_normalize]

	#Use barriers and convert single-integrator to unicycle commands
	dxi = si_barrier_cert(dxi, x[:2,:])
	dxu = si_to_uni_dyn(dxi,x)

	# Set the velocities of agents 1,...,N to dxu
	r.set_velocities(np.arange(N), dxu)

	# Iterate the simulation
	r.step()

fileDist.close()
filePos.close()
fileCorrect.close()

print("done")


#Call at end of script to print debug information and for your script to run on the Robotarium server properly
r.call_at_scripts_end()
