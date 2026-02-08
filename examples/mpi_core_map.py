import os
import sys

# Add project root to path to import mpi_utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from source.utils import mpi_utils

def main():
    try:
        from mpi4py import MPI
    except ImportError:
        print("mpi4py is required for this example.")
        return

    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    name = MPI.Get_processor_name()

    # --- MASTER (Rank 0) PREPARES DATA ---
    if rank == 0:
        # We create a list of data items (e.g., 0 to size-1)
        data = [i for i in range(size)]
        print(f"Master (Rank 0) on {name}: Scattering {len(data)} items to {size} workers...")
    else:
        data = None

    # --- STEP 1: SCATTER ---
    # comm.scatter takes the list 'data' and gives one item to each worker
    item = comm.scatter(data, root=0)

    # --- STEP 2: WORKER PROCESSING ---
    # Each core does work here.
    pid = os.getpid()

    # We square the number just to do some "math"
    result_value = item * item

    # Create a report string
    worker_report = (f"Rank {rank:02d} | PID {pid:6d} | "
                     f"Processed item {item:02d} -> {result_value:03d}")

    # --- STEP 3: GATHER ---
    # comm.gather collects all 'worker_report' strings back to Master
    all_reports = comm.gather(worker_report, root=0)

    # --- MASTER PRINTS RESULTS ---
    if rank == 0:
        print("\n--- RESULTS COLLECTED BY MASTER ---")
        for report in all_reports:
            print(report)
        print("-" * 40)
        print("Done.")

if __name__ == "__main__":
    main()