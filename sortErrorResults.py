import sys
import numpy as np

errorFile = sys.argv[1]
# initConditions = sys.argv[2]
N = int(sys.argv[2])

with open(errorFile) as file:
	content = file.readlines()

content = [x.strip() for x in content]

rows, cols = (N, N) 
maxVal = 999999

maxMat = [[maxVal for i in range(cols)] for j in range(rows)]
maxGraph = [["---" for i in range(cols)] for j in range(rows)]

maxListX = [maxVal for i in range(cols)]
maxGraphListX = ["---" for i in range(cols)]

maxListY = [maxVal for i in range(cols)]
maxGraphListY = ["---" for i in range(cols)]

maxListD = [maxVal for i in range(cols)]
maxGraphListD = ["---" for i in range(cols)]

correctPos = False

for i in content:
	subAvg = "average"
	subErr = "error"
	subRMSE = "RMSE:"
	subRMSEalternate = "rmse"
	subRMSEX = "RMSE X"
	subRMSEY = "RMSE Y"
	subRMSEDist = "RMSE DISTANCE"
	overall = "OVERALL"

	if subAvg in i or subErr in i or subRMSEalternate in i:
		# print(errorFile)
		tempIndex = content.index(i)
		placeholder = 0
		for j in range(tempIndex+1, tempIndex+N+1):
			splitLine = content[j].split(",")
			# print(splitLine)
			for k in range(N):
				if len(splitLine[k]) > 2 and splitLine[k] != "---":
					if float(splitLine[k]) < maxMat[placeholder][k]:
						maxMat[placeholder][k] = float(splitLine[k])
						splitTemp = i.split("_")
						# print(splitTemp)
						tempString = splitTemp[1]
						# tempString = "edge" + i[len(i)-3:len(i)-1]
						if placeholder != k:
							maxGraph[placeholder][k] = tempString
			placeholder+=1
	elif subRMSEX in i and overall not in i:
		correctPos = True
		#rmse x case
		splitLine = content[content.index(i)+1].split(",")
		for k in range(len(splitLine)-2):
			if len(splitLine[k]) > 2 and splitLine[k] != "---":
				if float(splitLine[k]) < maxListX[k]:
					maxListX[k] = float(splitLine[k])
					# tempString = "edge" + i[len(i)-3:len(i)-1]
					splitTemp = i.split("_")
					# print(splitTemp)
					tempString = splitTemp[1]
					# print(tempString)
					leader = i[len(i)-3:len(i)-2]
					if k != int(leader):
						maxGraphListX[k] = tempString
	elif subRMSEY in i and overall not in i:
		#rmse y case
		splitLine = content[content.index(i)+1].split(",")
		for k in range(len(splitLine)-2):
			if len(splitLine[k]) > 2 and splitLine[k] != "---":
				if float(splitLine[k]) < maxListY[k]:
					maxListY[k] = float(splitLine[k])
					# tempString = "edge" + i[len(i)-3:len(i)-1]
					splitTemp = i.split("_")
					tempString = splitTemp[1]
					# print(tempString)
					leader = i[len(i)-3:len(i)-2]
					if k != int(leader):
						maxGraphListY[k] = tempString
	elif subRMSEDist in i and overall not in i:
		#rmse distance case
		splitLine = content[content.index(i)+1].split(",")
		for k in range(len(splitLine)-2):
			if len(splitLine[k]) > 2 and splitLine[k] != "---":
				if float(splitLine[k]) < maxListD[k]:
					maxListD[k] = float(splitLine[k])
					# tempString = "edge" + i[len(i)-3:len(i)-1]
					splitTemp = i.split("_")
					# print(splitTemp)
					tempString = splitTemp[1]
					# print(tempString)
					leader = i[len(i)-3:len(i)-2]
					if k != int(leader):
						maxGraphListD[k] = tempString

file = open(errorFile, "a")

# print(maxGraph)
if correctPos == False:
	file.write("OVERALL:\n")
	# print(maxGraph)
	for i in range(N):
		for j in range(N):
			file.write(maxGraph[i][j] + ",")
		file.write("\n")
else:
	file.write("OVERALL RMSE X:\n")
	for i in range(N):
		file.write(maxGraphListX[i] + ",")
	file.write("\n\n")

	file.write("OVERALL RMSE Y:\n")
	for i in range(N):
		file.write(maxGraphListY[i] + ",")
	file.write("\n\n")

	file.write("OVERALL RMSE DISTANCE:\n")
	for i in range(N):
		file.write(maxGraphListD[i] + ",")


