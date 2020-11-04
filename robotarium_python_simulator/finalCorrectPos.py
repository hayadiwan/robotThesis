import sys
import math
import numpy as np
import copy 

def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

def countNotCalculated(listX):
	countNot = 0

	for i in range (len(listX)):
		if listX[i] == 6:
			countNot+=1

	return countNot

def findReference():
	for i in range(len(completedX)):
		if completedX[i] != 6 and (initialMatrix[i][refIndex] != 0 or initialMatrix[refIndex][i]):
			return i
	return -1

def calcError(measured, real):
	return ((measured - real) / real) * 100


def calculateCorrecPos():
	transitionX = currentIter[leader][0]
	transitionY = currentIter[leader][1]

	prevCo = (previousIter[co][0] - previousIter[leader][0], previousIter[co][1] - previousIter[leader][1])
	curCo = (currentIter[co][0] - transitionX, currentIter[co][1] - transitionY)

	dotProduct = (prevCo[0] * curCo[0]) + (prevCo[1] * curCo[1])
	magnitudes = distance(prevCo, (0, 0)) * distance(curCo, (0, 0))

	theta = dotProduct / magnitudes

	if theta > 1:
		dotProduct-=0.0000000000000001
		theta = dotProduct / magnitudes
		print(dotProduct)
		print(magnitudes)

	theta = math.degrees(math.acos(theta))

	if previousIter[leader][1] > currentIter[leader][1]:
		if theta > 0:
			theta = theta * -1
	else:
		if theta < 0:
			theta = theta * -1

	transformMatrix = []

	transformMatrix.append([math.cos(theta), -math.sin(theta), transitionX])
	transformMatrix.append([math.sin(theta), math.cos(theta), transitionY])
	transformMatrix.append([0, 0, 1])

	return transformMatrix
	
	#convert theta to neg if necessary
	#input into matrix
	#return matrix

positions = []
initialContent = []

N = sys.argv[1]
N = int(N)

co = 0
leader = 0

correctFile = open("correctPos.csv", "w")

correctFile.write("iteration" + "," + "id" + "," + "x" + "," + "y" + "," + "distance to actual" + "," + "x-error" + "," + "y-error" + "\n")

with open('pos.csv') as f:
    positions = f.readlines()

with open(sys.argv[2]) as file:
    initialContent = file.readlines()

fileIndex = 1

positions = [x.strip() for x in positions] 
initialContent = [x.strip() for x in initialContent] 

initialMatrix = []

for i in range(len(initialContent)):
	if initialContent[i] == "initial distances:":
		for j in range (i+1, i+(N+1)):
			splitLine = initialContent[j].split(",")
			initialMatrix.append(splitLine)

for i in range(len(initialMatrix)):
	countOut = 0
	for j in range(len(initialMatrix)):
		if float(initialMatrix[i][j]) != 0:
			countOut+=1
	if countOut == 1:
		co = i
	elif countOut == 0:
		leader = i

count = 0

previousIter = []
currentIter = []
iteration = 0

nextIndex = -1

refIndex = 0

first = True

#(0) add reference robot to completed list
completedX = np.zeros(N)
completedY = np.zeros(N)

for i in range (len(completedY)):
	completedX[i] = 6
	completedY[i] = 6

for i in range(1, N+1):
	splitPos = positions[i].split(",")
	iteration = splitPos[0]

	previousIter.append([float(splitPos[2]), float(splitPos[3])])


totalXDiff = np.zeros(N)
totalYDiff = np.zeros(N)
totalDistDiff = np.zeros(N)
totalXError = 0
totalYError = 0

#(1) take in 2 sections of pos.v
for i in range(N+2, len(positions)):
	splitLine = positions[i].split(",")

	if splitLine[0] == "iteration":
		for j in range(i+1, N + i + 1):
			splitPos = positions[j].split(",")
			iteration = splitPos[0]
			currentIter.append([float(splitPos[2]), float(splitPos[3])])

		transformMatrix = calculateCorrecPos() #store this value in a matrix

		# print(leader)
		# print(co)

		#for each non leader/co-leader vertex create an xy matrixn and multipy by earlier matrix
		#store results in file with associated robot id
		for j in range(N):
			if j != leader:
				xyMatrix = [previousIter[j][0] - previousIter[leader][0], previousIter[j][1] - previousIter[leader][1], 1]
				newxyMatrix = np.matmul(transformMatrix, xyMatrix)
				dist = distance((currentIter[j][0], currentIter[j][1]), (newxyMatrix[0], newxyMatrix[1]))

				totalXDiff[j]+=math.pow((xyMatrix[0]-currentIter[j][0]), 2)
				totalYDiff[j]+=math.pow((xyMatrix[1]-currentIter[j][1]), 2)

				measuredDistFromLeader = distance((currentIter[j][0], currentIter[j][1]), (currentIter[leader][0], currentIter[leader][1]))
				actualDistFromLeader = distance((xyMatrix[0], xyMatrix[1]), (currentIter[leader][0], currentIter[leader][1]))

				totalDistDiff[j]+=math.pow((actualDistFromLeader - measuredDistFromLeader), 2)

				errorX = abs(calcError(currentIter[j][0], xyMatrix[0]))
				errorY = abs(calcError(currentIter[j][1], xyMatrix[1]))

				totalXError+=errorX
				totalYError+=errorY

				distMeasured = distance((currentIter[j][0], currentIter[j][1]), (currentIter[leader][0], currentIter[leader][1]))
				distActual = distance((xyMatrix[0], xyMatrix[1]), (currentIter[leader][0], currentIter[leader][1]))
				errorDist = calcError(distMeasured, distActual)
				correctFile.write(str(iteration) + "," + ("robot" + str(j)) + "," + str(newxyMatrix[0]) + "," + str(newxyMatrix[1]) + "," + str(dist) + "," + str(errorX) + "," + str(errorY))
			correctFile.write("\n")

		previousIter = copy.deepcopy(currentIter)
		currentIter = []

		first = False

		correctFile.write("\n")

		count = 0

#THIS IS WHERE YOU DO RMSE
rmseX = np.zeros(N)
rmseY = np.zeros(N)
rmseDist = np.zeros(N)

for i in range(N):
	rmseX[i] = math.sqrt(totalXDiff[i] / int(iteration))
	rmseY[i] = math.sqrt(totalYDiff[i] / int(iteration))
	rmseDist[i] = math.sqrt(totalDistDiff[i] / int(iteration))

correctFile.write("RMSE X VALUES:\n")

for i in range(N):
	correctFile.write(str(rmseX[i]) + ",")
correctFile.write("\n")

correctFile.write("RMSE Y VALUES:\n")

for i in range(N):
	correctFile.write(str(rmseY[i]) + ",")
correctFile.write("\n")

correctFile.write("RMSE DISTANCE VALUES:\n")

for i in range(N):
	correctFile.write(str(rmseDist[i]) + ",")
correctFile.write("\n")

correctFile.write("AVERAGE X ERROR:\n")
correctFile.write(str(totalXError / int(iteration)) + "\n")
correctFile.write("AVERAGE Y ERROR:\n")
correctFile.write(str(totalYError / int(iteration)) + "\n")

correctFile.close()









