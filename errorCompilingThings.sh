# !/bin/bash

for counter in {1..6}
do
	if [[ $counter -gt 3 ]]
	then
		randomOrNotFilename="polygon"$counter
	else
		randomOrNotFilename="rand"$counter
	fi

	index=1
	while read f; do 
		filename1=$"rmseCorrect_graph"$index".csv"

		filename2=$"averageDist_graph"$index".csv"
		filename3=$"errorDist_graph"$index".csv"
		filename4=$"rmseDist_graph"$index".csv"

		directory=n$1/$randomOrNotFilename/_graph$index

		python temp.py $directory $filename1 $1 0
		python getAverageFromOverall.py $directory $filename2 $1 0
		python getAverageFromOverall.py $directory $filename3 $1 0
		python getAverageFromOverall.py $directory $filename4 $1 0

		let "index+=1"
	done < n$1/n$1.txt

	directory="n$1/$randomOrNotFilename"

	python "sortErrorResults.py" $directory/bestRMSECorrect.csv $1 

	python temp.py $directory bestRMSECorrect.csv $1 1

	python "sortErrorResults.py" $directory/bestaverages.csv $1
	python "sortErrorResults.py" $directory/besterrors.csv $1
	python "sortErrorResults.py" $directory/bestrmse.csv $1

	python getAverageFromOverall.py $directory bestaverages.csv $1 1
	python getAverageFromOverall.py $directory besterrors.csv $1 1
	python getAverageFromOverall.py $directory bestrmse.csv $1 1
done

directory="n$1"

python "sortErrorResults.py" $directory/bestRMSECorrect.csv $1 

python "sortErrorResults.py" $directory/bestaverages.csv $1
python "sortErrorResults.py" $directory/besterrors.csv $1
python "sortErrorResults.py" $directory/bestrmse.csv $1

python temp.py $directory bestRMSECorrect.csv $1 1

python getAverageFromOverall.py $directory bestaverages.csv $1 1
python getAverageFromOverall.py $directory besterrors.csv $1 1
python getAverageFromOverall.py $directory bestrmse.csv $1 1

