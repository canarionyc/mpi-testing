import os
import psutil
import sys
import platform

# Add project root to path to import mpi_utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from source.utils import mpi_utils

def main():
    # 1. Get MPI info using the new utility
    info = mpi_utils.get_mpi_info()
    rank = info['rank']
    size = info['size']
    hostname = info['name']

    # 2. Get System Information for this specific process
    pid = os.getpid()

    # Get the specific Logical Core this process is currently running on
    try:
        if platform.system() == "Windows":
            # On Windows, we check the 'affinity' which tells us which cores
            # this process is allowed to run on.
            p = psutil.Process()
            affinity = p.cpu_affinity()
            # If the process is pinned to one core, that list has one item.
            # Otherwise, we show the first available core it's allowed to use.
            core_id = affinity[0] if len(affinity) == 1 else f"Floating{affinity[:3]}..."
        else:
            # Linux/Unix way
            core_id = psutil.Process().cpu_num()
    except Exception:
        core_id = "Access Denied"

    # 3. Formulate the message
    role = "MASTER" if rank == 0 else "WORKER"

    message = (f"[{role}] Rank {rank:02d}/{size} | "
               f"PID: {pid} | Host: {hostname} | Core ID: {core_id}")

    # 4. Print the message
    print(message)

    # Barrier synchronization
    mpi_utils.barrier()

    if rank == 0:
        print("-" * 60)
        print(f"All {size} processes have checked in.")

if __name__ == "__main__":
    main()