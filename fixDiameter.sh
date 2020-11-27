# !/bin/bash

for counter in {1..6}
do
	if [[ $counter -gt 3 ]]
	then
		randomOrNotFilename="polygon"$counter
	else
		randomOrNotFilename="rand"$counter
	fi

	cd n$1/$randomOrNotFilename

	count=0
	for d in */ ; do
		if [[ $count == 0 ]]; then
			cd .. 
			cd ..
			let "count+=1"
		fi
		# cd n$1/polygon4
		if [[ $d == *"initialCond"* ]]; then
			cutString=$(echo $d | cut -d'/' -f 1)
	    # 	thirdString=""
		  	# filename="${d///$thirdString}"
		  	# echo "$cutString"
	    	python diameter.py $1 "n$1/$randomOrNotFilename/$cutString/$cutString.csv"
	    fi
	done
done