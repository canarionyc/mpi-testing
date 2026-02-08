import subprocess
import sys
import argparse
import multiprocessing
import os
import signal

def run_mpi():
    parser = argparse.ArgumentParser(description="MPI Runner for Python scripts")
    parser.add_argument("script", help="Path to the Python script to run")
    parser.add_argument("-n", "--np", type=int, help="Number of processes (default: all available cores)")
    parser.add_argument("-l", "--lines", action="store_true", help="Prefix output with rank")
    parser.add_argument("-o", "--output", help="File to redirect output to")
    parser.add_argument("-w", "--wdir", help="Working directory for the processes")
    parser.add_argument("--args", nargs=argparse.REMAINDER, help="Arguments to pass to the script")

    args = parser.parse_args()

    # Determine number of processes
    # (np variable is used later in print statements, but we redefined logic below)

    # Construct mpiexec command
    cmd = ["mpiexec"]
    
    if args.np:
        cmd.extend(["-n", str(args.np)])
    else:
        # If np is not specified, let mpiexec decide or use cpu_count if we want to be explicit
        # Most mpiexec implementations default to all cores or 1 depending on config.
        # Here we follow the previous logic of defaulting to all logical cores.
        np = multiprocessing.cpu_count()
        print(f"[*] Defaulting to {np} processes (CPU count)")
        cmd.extend(["-n", str(np)])
    
    if args.lines:
        cmd.append("-l")
    
    if args.wdir:
        if not os.path.isdir(args.wdir):
            print(f"[!] Error: Working directory '{args.wdir}' does not exist.")
            sys.exit(1)
        cmd.extend(["-wdir", args.wdir])
    
    # Python executable and script
    script_path = os.path.abspath(args.script)
    if not os.path.exists(script_path):
        print(f"[!] Error: Script '{args.script}' not found.")
        sys.exit(1)

    cmd.extend([sys.executable, script_path])
    
    # Append additional arguments if any
    if args.args:
        # If the user used --args, it might capture everything after it.
        # We need to make sure we don't include '--args' itself if it was passed.
        script_args = args.args
        if script_args and script_args[0] == '--args':
            script_args = script_args[1:]
        cmd.extend(script_args)

    print(f"[*] Executing: {' '.join(cmd)}")

    # Handle output redirection
    file_handle = None
    try:
        if args.output:
            # Ensure log directory exists
            log_dir = os.path.dirname(args.output)
            if log_dir and not os.path.exists(log_dir):
                os.makedirs(log_dir)
            file_handle = open(args.output, "w", encoding="utf-8")
            print(f"[*] Redirecting output to: {args.output}")

        process = subprocess.Popen(
            cmd, 
            stdout=file_handle if file_handle else sys.stdout,
            stderr=file_handle if file_handle else sys.stderr,
            text=True,
            bufsize=1 # Line buffered
        )
        
        # Wait for the process to complete
        return_code = process.wait()
        
        if return_code != 0:
            print(f"[!] MPI process exited with return code {return_code}")
            sys.exit(return_code)
        else:
            print("[*] MPI execution completed successfully.")

    except KeyboardInterrupt:
        print("\n[*] Interrupted by user. Terminating processes...")
        if process:
            # On Windows, taskkill might be more effective for mpiexec child processes
            if os.name == 'nt':
                subprocess.run(['taskkill', '/F', '/T', '/PID', str(process.pid)], 
                               capture_output=True)
            else:
                process.terminate()
        sys.exit(1)
    except Exception as e:
        print(f"[!] Unexpected error: {e}")
        sys.exit(1)
    finally:
        if file_handle:
            file_handle.close()

if __name__ == "__main__":
    run_mpi()
