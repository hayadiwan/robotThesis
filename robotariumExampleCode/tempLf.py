#Import Robotarium Utilities
import rps.robotarium as robotarium
from rps.utilities.transformations import *
from rps.utilities.graph import *
from rps.utilities.barrier_certificates import *
from rps.utilities.misc import *
from rps.utilities.controllers import *

#Other Imports
import numpy as np
import math

#calculates distance between two points
def distance(source_xy, target_xy):
	x_dist = math.pow(source_xy[0] - target_xy[0], 2)
	y_dist = math.pow(source_xy[1] - target_xy[1], 2)
	distance = math.sqrt(x_dist+y_dist)
	return distance

def distanceMatrix(endWeights, poses):
	#calculates distance between all vertices (edge and non-edge)
	for i in range(0, len(L)):
		for j in range(0, len(L)):
			if i != j:
				dist = distance([poses[0][i], poses[1][i]], [poses[0][j], poses[1][j]])
				endWeights[i][j] = dist
				average[i][j] = dist + average[i][j]
				error[i][j] = (abs((dist - distMatrix[i][j]) / distMatrix[i][j])) + error[i][j]
				if L[i][j] != 0:
					distDiff[i][j]+= math.pow((L[i][j] - dist), 2)
				else:
					distDiff[i][j]+= math.pow((L[j][i] - dist), 2)

	return endWeights

def undirectedMatrix(L):
	#makes directed matrix undirected
	for i in range (N):
		for j in range (N):
			if L[i][j] == 0 and i != j:
				L[i][j] = L[j][i]

	return L

def calcWaypoints():
	n = 20 #number of points you want generated
	r = 0.8 #radius of circle
	pi = math.pi
	x = []
	y = []

	#calculates 20 points (n) around a circle of radius 0.8 (r) 
	points = [(math.cos(2*pi/n*x)*r, math.sin(2*pi/n*x)*r) for x in range(0,n+1)]

	#goes through points and splits them into x and y lists
	for i in range (0, len(points)):
		x.append(points[i][0])
		y.append(points[i][1])

	return x, y

def calculateDataAndWriteToFile(numIter):
	#calculates all data values
	for i in range (len(average)):
		for j in range (len(average)):
			if i != j:
				average[i][j] = average[i][j] / numIter
				distDiff[i][j] = math.sqrt(distDiff[i][j] / numIter)
				error[i][j] = error[i][j] / numIter

	#writes data values to file
	writeDataToFile(fileDist, "average", average)
	writeDataToFile(fileDist, "error", error)
	writeDataToFile(fileDist, "RMSE", distDiff)

	fileDist.close()
	filePos.close()

def writeDataToFile(file, keyword, dataList):
	file.write(keyword + ": ")
	file.write("\n")

	#goes through matrix and writes data to file
	for i in dataList:
		for j in i:
			file.write(str(j) + ",")
		file.write("\n")
	file.write("\n")

def setInit():
	# Define goal points by removing orientation from poses
	goal_points = generate_initial_conditions(N)

	for i in range (N):
	    goal_points[0][i] = xInit[i]
	    goal_points[1][i] = yInit[i]
	print(goal_points)

	# Create unicycle position controller
	unicycle_position_controller = create_clf_unicycle_position_controller()

	# Create barrier certificates to avoid collision
	uni_barrier_cert = create_unicycle_barrier_certificate()

	# define x initially
	x = r.get_poses()
	r.step()

	distList = np.zeros(N)

	# While the number of robots at the required poses is less than 5
	closeEnough = 0
	while (closeEnough != 5):
	    closeEnough = 0

	    # Get poses of agents
	    x = r.get_poses()

	    #check if robots are close enough to their initial positions
	    for i in range (N):
	        dist = distance((x[0][i], x[1][i]), (xInit[i], yInit[i]))

	        if dist < 0.1:
	            closeEnough+=1
	        distList[i] = dist

	    # Create single-integrator control inputs
	    dxu = unicycle_position_controller(x, goal_points[:2][:])

	    # Create safe control inputs (i.e., no collisions)
	    dxu = uni_barrier_cert(dxu, x)

	    # Set the velocities by mapping the single-integrator inputs to unciycle inputs
	    r.set_velocities(np.arange(N), dxu)

	    # Iterate the simulation
	    r.step()
    #print how far each robot is from their desired starting positions once they start moving
	print(distList)

# Experiment Constants
iterations = 7000 #Run the simulation/experiment for 5000 steps (5000*0.033 ~= 2min 45sec)
N=8 #Number of robots to use, this must stay 4 unless the Laplacian is changed.
initCondFile = "initialCond_edge02_graph1_1.csv"
close_enough = 0.12 #How close the leader must get to the waypoint to move to the next one.
undirected = 0

# For computational/memory reasons, initialize the velocity vector
dxi = np.zeros((2,N))

#Initialize leader state
state = 0

#Limit maximum linear speed of any robot
magnitude_limit = 0.15

# Create gains for our formation control algorithm
formation_control_gain = 10
desired_distance = 0.3

#calculate and create waypoints matrix (these are the destination points)
x, y = calcWaypoints()

waypoints = np.array([x, y])
numberOfPoints = len(waypoints[0])

rows, cols = (N, N) 
L = [[0 for i in range(cols)] for j in range(rows)]
startingXDist = [[0 for i in range(cols)] for j in range(rows)]
startingYDist = [[0 for i in range(cols)] for j in range(rows)]

#set up initial condition points
xInit = np.array([-0.09058949891226337, -0.3054735507552907, -0.46357320758660714, -0.1422233565231661, 0.40267179251306495, -0.2750819901126337, 0.436821975784938, -0.21073639652014298])
yInit = np.array([0.8766176996648941, 0.4308308553453131, 0.4842908782549765, 0.4615894802075852, 0.5345775134613702, 0.6919585121420708, 0.50575300516742, 0.654308850226152])

# Initial Conditions to Avoid Barrier Use in the Beginning.
third_vector = np.zeros(N)
initial_conditions = np.array([xInit, yInit, [0,	0,	0,	0,	0,	0,	0,	0]])

#instantiate leader
leader = 0

#instantiate adjacency matrix
L = np.array([[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.4948747986156571, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.5413290882024326, 0.16689360544874618, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.41822778267074406, 0.16612260207522755, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.6002484407282738, 0.7157046850921875, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.261029681925079, 0.0, 0.28045460457814736, 0.0, 0.0, 0.0, 0.0, 0.0], 
	[0.6447507156002089, 0.0, 0.0, 0.5807270562016899, 0.0, 0.0, 0.0, 0.0], 
	[0.2526984399310285, 0.0, 0.0, 0.0, 0.6249841593004429, 0.0, 0.0, 0.0]])

#UNDIRECTED CASE
if undirected == 1:
	L = undirectedMatrix(L)

rows, cols = (len(L), len(L)) 
distMatrix = [[0 for i in range(cols)] for j in range(rows)]

#calculates initial distances between all vertices (edge and non-edge)
for i in range(len(L)):
	for j in range(len(L)):
		distMatrix[i][j] = distance((xInit[i], yInit[i]), (xInit[j], yInit[j]))
distMatrix = np.array(distMatrix)

xPos = [-0.594, 1.002, -0.168, 0.597, 0.607, 1.047, 0.235, 0.638]
yPos = [-0.056, 0.729, -0.11, 0.728, 0.311, 0.308, -0.476, -0.448]

robotariumInit = np.array([xPos, yPos, [0,0,0,0,0,0,0,0]])

# Instantiate the Robotarium object with these parameters
r = robotarium.Robotarium(number_of_robots=N, show_figure=True, initial_conditions=robotariumInit, sim_in_real_time=True)

#get robots to their starting positions 
setInit()

x = r.get_poses()
r.step()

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
average = np.zeros([rows, cols], dtype = float)
distDiff = np.zeros([rows, cols], dtype = float)
error = np.zeros([rows, cols], dtype = float)
distList = np.zeros(rows)

#set up files to write data to
fileDist = open("distances.txt", "w")
filePos = open("lfPos.txt", "w")
headers = "iteration,id,distances\n"

for t in range(iterations):
	fileDist.write(headers)

	x = r.get_poses()

	#writes distance matrix at this iteration to distances.csv
	endWeights = distanceMatrix(endWeights, x)
	index = 0
	for ind in endWeights:
		tempStr = ""
		for c in ind:
			tempStr+=(str(c) + ", ")
		
		fileDist.write(str(t) + "," + ("robot" + str(index)) + "," + tempStr)
		fileDist.write("\n")
		index+=1
	fileDist.write("\n")

	# Get the most recent pose information from the Robotarium. The time delay is
	# approximately 0.033s
	xi = uni_to_si_states(x)

	headers = "iteration,id,x,y\n"
	filePos.write(headers)

	#writes position of each robot to lfPos.csv
	for i in range (N):
		filePos.write(str(t) + "," + ("robot" + str(i)) + "," + str(x[0][i]) + "," + str(x[1][i]))
		filePos.write("\n")
	filePos.write("\n")

	#Follower movement
	for i in range(1,N):
		# Zero velocities and get the topological neighbors of agent i
		dxi[:,[i]]=np.zeros((2,1))
		neighbors = topological_neighbors(L,i)

		for j in neighbors:
			dxi[:,[i]] += formation_control_gain*(np.power(np.linalg.norm(x[:2,[j]]-x[:2,[i]]), 2)-np.power(desired_distance, 2))*(x[:2,[j]]-x[:2,[i]])

	#Leader movement
	waypoint = waypoints[:,state].reshape((2,1))
	dxi[:,[leader]] = leader_controller(x[:2,[leader]], waypoint)

	for i in range (N):
		dist = distance((x[0][i], x[1][i]), (xInit[i], yInit[i]))
		distList[i] = dist

	#if leader is close enough to the next waypoint (destination point) move to the next waypoint
	if np.linalg.norm(x[:2,[leader]] - waypoint) < close_enough:
		state = (state + 1)%numberOfPoints
		
		#if state == 0 then full path has been completed so write all data and exit
		if state == 0:
			fileDist.write(str(t))
			calculateDataAndWriteToFile(t)
			r.call_at_scripts_end()
			exit(0)

	# Keep single integrator control vectors under specified magnitude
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

calculateDataAndWriteToFile(t)
