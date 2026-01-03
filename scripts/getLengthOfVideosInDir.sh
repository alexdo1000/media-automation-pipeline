for FILE in *; do ffprobe -i $FILE -show_entries format=duration -v quiet -of csv="p=0"; done
