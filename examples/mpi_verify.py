from mpi4py import MPI
import psutil
import os


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    p = psutil.Process()
    # .cpu_affinity() returns a list of logical cores the process is allowed to use
    affinity = p.cpu_affinity()

    # If the process is pinned to one core, the list length is 1
    if len(affinity) == 1:
        status = f"PINNED to Core {affinity[0]}"
    else:
        status = f"FLOATING across {len(affinity)} cores: {affinity[:3]}..."

    print(f"Rank {rank:02d}/{size} | PID: {p.pid} | {status}")


if __name__ == "__main__":
    main()