import sys

#just for rmseCorrect
directory = sys.argv[1]
filename = sys.argv[2]
N = int(sys.argv[3])

fileAndDir = directory + "/" + filename
with open(fileAndDir) as file:
    content = file.readlines()
content = [x.strip() for x in content]

#identifies where overall matrix is (edges that perform nest)
index = content.index("OVERALL RMSE X:")

#counts how many times each graph performs best
dictBest = {}
for i in range (index + 1, index + 8, 3):
	splitLine = content[i].split(",")
	
	for j in splitLine:
		key = j
		if "edge" in key:
			if key in dictBest:
				dictBest[key]+=1
			else:
				dictBest[key] = 0

maxVal = 0
maxEdge = ""
tempMax = ""

#identifies best performing edges
for i in dictBest:
	if dictBest[i] > maxVal:
		maxVal = dictBest[i]
		maxEdge = i

splitDir = directory.split("/")
index = -1

#identifies location of error statistics for edge
for i in content:
	if "RMSE X for" in i and maxEdge in i:
		index = content.index(i)
		tempMax = i

tempIndex = 0

#creates new file to write error matrix of maxEdge
if int(sys.argv[4]) == 0:
	fileMatrix = open(splitDir[0] + "/" + splitDir[1] + "/" + "bestRMSECorrect.csv", "a")
	addString = splitDir[2] + " " + splitDir[1] + " " + maxEdge + ":\n"
elif int(sys.argv[4]) == 1:
	fileMatrix = open(splitDir[0] + "/" + "bestRMSECorrect.csv", "a")
	addString = "_" + maxEdge + "\n"

#writes error statistics for best edge to file matrix file
if int(sys.argv[4]) < 2:
	for i in range (index+1, index + 6, 2):
		if tempIndex == 0:
			fileMatrix.write("\nRMSE X for " + addString)
		elif tempIndex == 1:
			fileMatrix.write("\nRMSE Y for " + addString)
		else:
			fileMatrix.write("\nRMSE DISTANCE for " + addString)

		splitLine = content[i].split(",")

		for j in splitLine:
			fileMatrix.write(j + ",")

		tempIndex+=1

	fileMatrix.write("\n")

#writes best performing edge to file
if int(sys.argv[4]) == 0:
	edgeString = maxEdge + "," + splitDir[1] + "," + splitDir[2]
	index = content.index("RMSE X for " + maxEdge + ":")
else:
	index = content.index("RMSE X for _" + maxEdge)
	splittempMax = tempMax.split("_")
	edgeString = splittempMax[1]

tempCount = 0

fileTemp = open(fileAndDir, "a")

fileTemp.write("\nBEST EDGE:\n")
fileTemp.write(edgeString)


