# !/bin/bash

python3 makeLists.py $1

python3 rankResults.py $1

directory="finishedSim/n$1"

mkdir $directory/Ranking
mkdir $directory/Ranking/EdgeAndNonEdge
mkdir $directory/Ranking/OnlyEdges
mkdir $directory/Ranking/Unsorted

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