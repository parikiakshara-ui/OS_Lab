AIM AND THEORY
Navigate the Linux directory tree and create, inspect, copy, move and remove files and directories.
The root directory (/) is the starting point of the Linux directory tree. An absolute path begins with /; a relative path is interpreted from the current working directory.
LABORATORY SETUP
Use Linux with Bash, a text editor, standard utilities and Python 3. Open a terminal or sign in to https://shell.cloud.google.com/. Work in a new practice directory, not a system directory. Session 3 uses Python os interfaces; native Windows Python does not support os.fork().
CODE:
whoami
pwd
bash --version
python3 --version
1A. File and directory navigation
mkdir -p ~/os-lab/s1
cd ~/os-lab/s1
pwd
mkdir notes backup
cd notes
pwd
cd ..
ls
cd /
pwd
cd ~/os-lab/s1
Create, copy, move and delete files
touch notes/a.txt
printf "Linux\nShell\nOS\n" > notes/a.txt
cp notes/a.txt backup/a.txt
mv notes/a.txt notes/report.txt
ls -l notes backup
cat notes/report.txt
mkdir empty
rmdir empty
rm -i backup/a.txt
date
cal
who
whoami
echo "Hello OS"
clear
history
wc -l notes/report.txt
sort notes/report.txt
grep -n Shell notes/report.txt
find . -name "*.txt"
