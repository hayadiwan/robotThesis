import sys
import math
import numpy as np
import copy 

#returns distance between two points
def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

def calculateCorrecPos():
	#gets transition (x, y) values for rightmost column of transformation matrix
	#transition values will be the (x, y) values that the leader is currently at
	transitionX = currentIter[leader][0]
	transitionY = currentIter[leader][1]

	#find (x, y) distances between co-leader and leader (shift both vectors to (0, 0))
	prevCo = (previousIter[co][0] - previousIter[leader][0], previousIter[co][1] - previousIter[leader][1])
	curCo = (currentIter[co][0] - transitionX, currentIter[co][1] - transitionY)

	#calculate dot product and magnitude of vectors
	dotProduct = (prevCo[0] * curCo[0]) + (prevCo[1] * curCo[1])
	magnitudes = distance(prevCo, (0, 0)) * distance(curCo, (0, 0))

	#calculate theta
	theta = dotProduct / magnitudes

	#adjust for weird rounnding error in csv files
	if theta > 1:
		dotProduct-=0.0000000000000001
		theta = dotProduct / magnitudes

	#convert theta to degrees
	theta = math.degrees(math.acos(theta))

	#adjust for positive or negative degree (this is just an extra check, shouldn't be needed)
	if previousIter[leader][1] > currentIter[leader][1]:
		if theta > 0:
			theta = theta * -1
	else:
		if theta < 0:
			theta = theta * -1

	#create the transformation matrix
	transformMatrix = []
	transformMatrix.append([math.cos(theta), -math.sin(theta), transitionX])
	transformMatrix.append([math.sin(theta), math.cos(theta), transitionY])
	transformMatrix.append([0, 0, 1])

	return transformMatrix

positions = []
initialContent = []

N = int(sys.argv[1])
initialCondFile = sys.argv[2]

co = 0
leader = 0

#open file to write on
correctFile = open("correctPos.csv", "w")

#read in position file and initial condition file
with open('lfPos.csv') as f:
    positions = f.readlines()
with open(initialCondFile) as file:
    initialContent = file.readlines()

positions = [x.strip() for x in positions] 
initialContent = [x.strip() for x in initialContent] 

initialMatrix = []

#find leader and co-leader
index = initialContent.index("Leader:")
leader = int(initialContent[index + 1])
co = int(initialContent[index + 4])

previousIter = []
currentIter = []
iteration = 0

#read in first position set for all vertices
for i in range(1, N+1):
	splitPos = positions[i].split(",")
	iteration = splitPos[0]

	previousIter.append([float(splitPos[2]), float(splitPos[3])])

totalDistDiff = np.zeros(N)

#for loop takes in another position matrix and calculates correct positions using calculateCorrectPos() method above
for i in range(N+2, len(positions)):
	splitLine = positions[i].split(",")

	if splitLine[0] == "iteration":
		correctFile.write("iteration" + "," + "id" + "," + "x" + "," + "y" + "," + "distance to actual" + "\n")
		for j in range(i+1, N + i + 1):
			splitPos = positions[j].split(",")
			iteration = splitPos[0]
			currentIter.append([float(splitPos[2]), float(splitPos[3])])

		#calculate transformation matrix 
		transformMatrix = calculateCorrecPos() 

		#for each non leader vertex create an xy matrix and multipy by earlier matrix
		#store results in file with associated robot id
		for j in range(N):
			if j != leader:
				xyMatrix = [previousIter[j][0] - previousIter[leader][0], previousIter[j][1] - previousIter[leader][1], 1]
				newxyMatrix = np.matmul(transformMatrix, xyMatrix)

				#calculate distance between vertex currect position and where vertex should be 
				dist = distance((currentIter[j][0], currentIter[j][1]), (newxyMatrix[0], newxyMatrix[1]))

				#add squared distance values for RMSE calculation
				totalDistDiff[j]+=math.pow(dist, 2)

				correctFile.write(str(iteration) + "," + ("robot" + str(j)) + "," + str(newxyMatrix[0]) + "," + str(newxyMatrix[1]) + "," + str(dist))
			else:
				correctFile.write(str(iteration) + "," + ("robot" + str(j)) + "," + str(currentIter[j][0]) + "," + str(currentIter[j][1]) + "," + str(0))
			correctFile.write("\n")

		#make current positions into previous positions so a new current positions can be read in for next iteration
		previousIter = copy.deepcopy(currentIter)
		currentIter = []
		correctFile.write("\n")

#THIS IS WHERE YOU DO RMSE
rmseDist = np.zeros(N)

#calculate RMSE value for each vertex
for i in range(N):
	rmseDist[i] = math.sqrt(totalDistDiff[i] / int(iteration))

#write RMSE values for each vertex to file
correctFile.write("RMSE DISTANCE VALUES:\n")
for i in range(N):
	correctFile.write(str(rmseDist[i]) + ",")
correctFile.write("\n")

correctFile.close()
