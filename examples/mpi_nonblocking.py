import os
import sys
import time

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

    if size < 2:
        print("This example requires at least 2 processes.")
        return

    if rank == 0:
        # Master sends data to all workers non-blocking
        requests = []
        for i in range(1, size):
            data = {"msg": f"Hello from master to worker {i}", "value": i*10}
            print(f"[Master] Sending data to worker {i}...")
            req = comm.isend(data, dest=i, tag=11)
            requests.append(req)
        
        # Wait for all sends to complete
        MPI.Request.waitall(requests)
        print("[Master] All sends completed.")
        
        # Receive results back
        results = []
        for i in range(1, size):
            print(f"[Master] Waiting for result from worker {i}...")
            res = comm.recv(source=i, tag=12)
            results.append(res)
            print(f"[Master] Received: {res}")
            
    else:
        # Worker receives data
        req = comm.irecv(source=0, tag=11)
        data = req.wait()
        print(f"[Worker {rank}] Received: {data}")
        
        # Simulate some work
        time.sleep(rank * 0.1)
        
        # Send result back
        result = {"worker": rank, "processed": data["value"] ** 2}
        print(f"[Worker {rank}] Sending result back...")
        comm.send(result, dest=0, tag=12)

    mpi_utils.barrier()
    if rank == 0:
        print("[Master] All work completed.")

if __name__ == "__main__":
    main()
