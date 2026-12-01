errors=$(grep -i -c "error" sample.log)
info=$(grep -i -c "info" sample.log)
echo "NUMBER OF ERRORS FOUND: $errors"
echo "NUMBER OF INFO FOUND:$info"
