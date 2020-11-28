import sys

directory = sys.argv[1]
filename = sys.argv[2]
N = int(sys.argv[3])

#identifies which error file we are looking at
if "average" in filename:
	keyword = "averages"
elif "error" in filename: 
	keyword = "errors"
elif "rmse" in filename:
	keyword = "rmse"

#opens file and reads in lines
fileAndDir = directory + "/" + filename
with open(fileAndDir) as file:
    content = file.readlines()
content = [x.strip() for x in content]

#gets position of overall matrix in error file passed in
indices = [i for i, s in enumerate(content) if 'OVERALL:' in s]
index = indices[0]

dictBest = {}

#counts how many times each graph performs best
for i in range (index + 1, index + N + 1):
	splitLine = content[i].split(",")

	for key in splitLine:
		if "edge" in key:
			if key in dictBest:
				dictBest[key]+=1
			else:
				dictBest[key] = 0

maxVal = -1
maxEdge = ""

#compares graphs and graph with most "best" values is the "maxEdge"
for key in dictBest:
	if dictBest[key] > maxVal:
		maxVal = dictBest[key]
		maxEdge = key

splitDir = directory.split("/")

index = -1

#identifies location of error matrix (in file) for maxEdge
for i in content:
	if keyword in i and maxEdge in i:
		index = content.index(i)
		tempMax = i

#creates new file to write error matrix of maxEdge
if int(sys.argv[4]) == 0:
	fileMatrix = open(splitDir[0] + "/" + splitDir[1] + "/" + "best" + keyword + ".csv", "a")
	addString = splitDir[2] + " " + splitDir[1] + " " + maxEdge + ":\n"
elif int(sys.argv[4]) == 1:
	fileMatrix = open(splitDir[0] + "/" + "best" + keyword + ".csv", "a")
	addString = "_" + maxEdge + "\n"

#writes title of maxEdge (graph, random point, maxEdge)
fileMatrix.write("\n" + keyword + " for " + addString)

#writes error matrix to fileMatrix
if int(sys.argv[4]) < 2:
	for i in range (index + 1, index + N + 1):
		splitLine = content[i].split(",")

		for j in splitLine:
			fileMatrix.write(j + ",")
		fileMatrix.write("\n")
	fileMatrix.write("\n")

#identifies what to write as "best edge"
if int(sys.argv[4]) == 0:
	edgeString = maxEdge + "," + splitDir[1] + "," + splitDir[2]
else:
	edgeString = splittempMax[1]

tempCount = 0

fileTemp = open(fileAndDir, "a")

#writes bestEdge to errorFile passed in
fileTemp.write("\nBEST EDGE:\n")
fileTemp.write(edgeString)
