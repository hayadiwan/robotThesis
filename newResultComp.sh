# !/bin/bash


sh ./conversionsAndIterations.sh $1

#goes through rand1, rand2, rand3
#if you want to add folders keep same naming convention and increase for loop upper bound
for counter in {1..3} 
do
	# swaps from rand1-3 to polygon 1-3
	randomOrNotFilename="rand"$counter

	index=1
	#calculate average RMSD values under one undirected framework
	while read f; do 
		filename1=$"rmseCorrect_graph"$index".csv"
		filename2=$"errorDist_graph"$index".csv"
		filename3=$"rmseDist_graph"$index".csv"

		directory=finishedSim/n$1/$randomOrNotFilename/_graph$index

		#perform edge and non edge error calculations
		python3 averageRMSECompare.py rmseError.csv $1 $directory 0 0
		python3 averageRMSECompare.py $filename3 $1 $directory 0 0

		#perform correct position error calculations
		python3 averageRMSECompare.py $filename1 $1 $directory 0 0

		#perform only edge error calculations
		python3 averageRMSECompare.py rmseError.csv $1 $directory 0 1
		python3 averageRMSECompare.py $filename3 $1 $directory 0 1

		#find fewest number of iterations taken
		python3 bestIteration.py $directory

		let "index+=1"
	done < finishedSim/n$1/n$1.txt

	#calculate best average among all undirected frameworks
	directory="finishedSim/n$1/$randomOrNotFilename"

	#perform edge and non edge error calculations
	python3 averageRMSECompare.py bestAvgRmse.csv $1 $directory 1 0
	python3 averageRMSECompare.py bestAvgErrorRmse.csv $1 $directory 1 0

	#perform correct position error calculations
	python3 averageRMSECompare.py bestAvgRmseCorrect.csv $1 $directory 1 0

	#perform only edge error calculations
	python3 averageRMSECompare.py bestAvgRmseOnlyEdges.csv $1 $directory 1 1
	python3 averageRMSECompare.py bestAvgErrorRmseOnlyEdges.csv $1 $directory 1 1

	#find fewest number of iterations taken
	python3 bestIteration.py $directory
done

#calculate best average among all 3 point sets
directory="finishedSim/n$1"

#perform edge and non edge error calculations
python3 averageRMSECompare.py bestAvgRmse.csv $1 $directory 1 0
python3 averageRMSECompare.py bestAvgErrorRmse.csv $1 $directory 1 0

#perform correct position error calculations
python3 averageRMSECompare.py bestAvgRmseCorrect.csv $1 $directory 1 0

#perform only edge error calculations
python3 averageRMSECompare.py bestAvgRmseOnlyEdges.csv $1 $directory 1 1
python3 averageRMSECompare.py bestAvgErrorRmseOnlyEdges.csv $1 $directory 1 1

#find fewest number of iterations taken
python3 bestIteration.py $directory

#get averages and place items in list
python3 makeLists.py $1

# #order all average RMSD values from valid simulations
python3 rankResults.py $1

#make appropriate directories and move files into place
mkdir $directory/Ranking
mkdir $directory/Ranking/EdgeAndNonEdge
mkdir $directory/Ranking/OnlyEdges
mkdir $directory/Ranking/Unsorted

mkdir $directory/Tournament
mkdir $directory/Tournament/AverageRMSE
mkdir $directory/Tournament/AverageRMSE/EdgeAndNonEdge
mkdir $directory/Tournament/AverageRMSE/OnlyEdges

mv $directory/besterrors.csv $directory/Tournament
mv $directory/bestRMSECorrect.csv $directory/Tournament
mv $directory/bestrmse.csv $directory/Tournament
mv $directory/iterationsTaken.csv $directory/Tournament

mv $directory/bestAvgRmse.csv $directory/Tournament/AverageRMSE/EdgeAndNonEdge
mv $directory/bestAvgErrorRmse.csv $directory/Tournament/AverageRMSE/EdgeAndNonEdge
mv $directory/bestAvgRmseCorrect.csv $directory/Tournament/AverageRMSE
mv $directory/bestAvgRmseOnlyEdges.csv $directory/Tournament/AverageRMSE/OnlyEdges
mv $directory/bestAvgErrorRmseOnlyEdges.csv $directory/Tournament/AverageRMSE/OnlyEdges

mv $directory/avgErrorRmseRanking.csv $directory/Ranking/EdgeAndNonEdge
mv $directory/avgRmseCorrectRanking.csv $directory/Ranking
mv $directory/avgRmseRanking.csv $directory/Ranking/EdgeAndNonEdge
mv $directory/avgErrorRmseOnlyEdgesRanking.csv $directory/Ranking/OnlyEdges
mv $directory/avgRmseOnlyEdgesRanking.csv $directory/Ranking/OnlyEdges
mv $directory/percentErrorRanking.csv $directory/Ranking/EdgeAndNonEdge
mv $directory/percentErrorOnlyEdgesRanking.csv $directory/Ranking/OnlyEdges

mv $directory/avgErrorRmseList.csv $directory/Ranking/Unsorted
mv $directory/avgErrorRmseOnlyEdgesList.csv $directory/Ranking/Unsorted
mv $directory/avgRmseList.csv $directory/Ranking/Unsorted
mv $directory/avgRmseCorrectList.csv $directory/Ranking/Unsorted
mv $directory/avgRmseOnlyEdgesList.csv $directory/Ranking/Unsorted
mv $directory/percentErrorList.csv $directory/Ranking/Unsorted
mv $directory/percentErrorOnlyEdgesList.csv $directory/Ranking/Unsorted

# #create RMSD vs diameter charts 
sh ./charts.sh $1

python3 aggregateCharts.py
