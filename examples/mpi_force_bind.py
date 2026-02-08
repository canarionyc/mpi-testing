from mpi4py import MPI
import psutil
import os


def bind_to_core(rank):
    """
    Forces the current process to run ONLY on the core matching its Rank.
    """
    try:
        p = psutil.Process()

        # 1. Get the total logical CPUs available
        # logical=True ensures we see all 24 threads/cores
        total_cores = psutil.cpu_count(logical=True)

        # 2. Calculate target core (Round Robin if ranks > cores)
        target_core = rank % total_cores

        # 3. FORCE the affinity
        # This overrides whatever Windows or MPI set previously
        p.cpu_affinity([target_core])

        return target_core
    except Exception as e:
        # If binding fails, return -1
        return -1


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    # --- STEP 1: FORCE PINNING ---
    # We attempt to lock this process to a specific core
    target_core = bind_to_core(rank)

    # --- STEP 2: VERIFY ---
    p = psutil.Process()

    # Check the mask (Allowed cores)
    try:
        current_affinity = p.cpu_affinity()
    except:
        current_affinity = "Unknown"

    # Check the ACTUAL core execution is happening on right now
    try:
        # cpu_num() is supported on Windows since psutil 5.1.0
        current_core = p.cpu_num()
    except AttributeError:
        # Fallback for older psutil or permission errors
        current_core = "Unknown"

    # --- STEP 3: SAFE PRINTING ---
    # Determine state
    # If affinity list has exactly 1 item, we are successfully pinned.
    if isinstance(current_affinity, list) and len(current_affinity) == 1:
        state = "PINNED"
    else:
        state = "FLOATING"

    # Format strings safely to avoid the crash you saw
    tgt_str = f"{target_core:02d}" if target_core != -1 else "ERR"

    if isinstance(current_core, int):
        act_str = f"{current_core:02d}"
    else:
        act_str = "Unknown"

    # Print the status
    print(f"Rank {rank:02d} | Target: {tgt_str} | Actual: {act_str} | Mask: {current_affinity} -> {state}")


if __name__ == "__main__":
    main()