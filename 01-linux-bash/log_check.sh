if [ ! -f "$1" ] ;then
 echo "$1 :File Not Found"
exit 1;
fi
errors=$(grep -i -c "error" $1)
info=$(grep -i -c "info" $1)
echo "NUMBER OF ERRORS FOUND: $errors"
echo "NUMBER OF INFO FOUND:$info"

