import os
import sys

# Add project root to path to import mpi_utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from source.utils import mpi_utils

def main():
    # Use mpi_utils for consistent behavior
    info = mpi_utils.get_mpi_info()
    rank = info['rank']
    size = info['size']
    processor_name = info['name']

    # Simple logic: Each worker identifies itself
    print(f"Hello! I am process {rank} of {size}. "
          f"Running on {processor_name} (OS PID: {os.getpid()})")

    # Synchronization point
    mpi_utils.barrier()

    if rank == 0:
        print("-" * 30)
        print("Master process: All workers have reported in.")

if __name__ == "__main__":
    main()