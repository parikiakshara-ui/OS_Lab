AIM AND THEORY
Linux discretionary permissions specify access for owner (u), group (g) and others (o). For ordinary files, r permits reading, w writing and x execution. For directories, r lists names, w allows changes to entries subject to other checks, and x allows traversal.
The permission string -rw-r----- represents a regular file: owner read/write, group read, and others no access.
CODE:
2A. Inspect and modify permissions
mkdir -p ~/os-lab/s2
cd ~/os-lab/s2
printf "Permission demo\n" > access.txt
ls -l access.txt
chmod u=rw,g=r,o= access.txt
ls -l access.txt
chmod 640 access.txt
ls -l access.txt
2B. Process monitoring and job control
A process is a program in execution, identified by a process ID (PID). ps gives a snapshot; top gives a live view. Shell job control tracks jobs started by that interactive shell.
PID identifies a running process; jobs uses a shell-local job number such as %1. These are not the same identifier.
ps
ps -f
top
Observe PID, CPU and memory columns in top; press q to quit. Do the following in the same interactive Bash terminal, not inside a script.
sleep 120 &
jobpid=$!
ps -p "$jobpid"
jobs -l
fg
While sleep is in the foreground, press Ctrl+Z to suspend it. Then enter:
jobs
bg
jobs
kill "$jobpid"
wait "$jobpid"
jobs
