AIM AND THEORY
Aim: create a child process, observe parent and child identifiers, replace the child program using exec and make the parent wait for termination.
Python’s os module provides low-level POSIX process interfaces. Errors normally raise OSError instead of returning the C-style error value -1. For this exercise, fork creates one child, exec replaces its program, and wait reaps it.
CODE:
Create the Python file
mkdir -p ~/os-lab/s3
cd ~/os-lab/s3
nano process_demo.py
Program 1: process_demo.py
import os
import sys

def main():
    print(f"Parent PID: {os.getpid()}", flush=True)
    try:
        pid = os.fork()
    except OSError as error:
        print(f"fork failed: {error}", file=sys.stderr)
        return 1

    if pid == 0:
        print(f"Child PID: {os.getpid()}, "
              f"PPID: {os.getppid()}", flush=True)
        try:
            os.execlp("echo", "echo", "Child ran echo via exec")
        except OSError as error:
            print(f"exec failed: {error}", file=sys.stderr,
                  flush=True)
            os._exit(127)

    try:
        child, status = os.wait()
    except OSError as error:
        print(f"wait failed: {error}", file=sys.stderr)
        return 1

    if os.WIFEXITED(status):
        code = os.WEXITSTATUS(status)
        print(f"Child {child} exited with status {code}")
        return code
    print(f"Child {child} did not exit normally")
    return 1

if __name__ == "__main__":
    sys.exit(main())
