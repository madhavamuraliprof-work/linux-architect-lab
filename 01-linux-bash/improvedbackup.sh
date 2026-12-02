#!/bin/bash
#!/bin/bash
direct=$1
if [ ! -d "$direct" ] ; then
echo "Folder  $direct doesn't exist"
exit 1
else
name=backup$(date +%F).tar.gz
tar -czf $name $direct
sha256sum $name >$name.sha256
sha256sum -c $name.sha256
fi
