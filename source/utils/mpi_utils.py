import sys
import os
import subprocess
import socket

def is_mpi_available():
    """
    Checks if MPI is available by looking for mpiexec and trying to import mpi4py.
    """
    try:
        import mpi4py
        mpi_installed = True
    except ImportError:
        mpi_installed = False

    try:
        # Check if mpiexec is in the PATH
        subprocess.run(["mpiexec", "--version"], capture_output=True, check=False)
        mpiexec_available = True
    except FileNotFoundError:
        mpiexec_available = False

    return mpi_installed, mpiexec_available

def get_mpi_info():
    """
    Returns MPI rank and size if running under MPI, otherwise (0, 1).
    Also returns the processor name.
    """
    try:
        from mpi4py import MPI
        comm = MPI.COMM_WORLD
        rank = comm.Get_rank()
        size = comm.Get_size()
        name = MPI.Get_processor_name()
        is_mpi = True
    except ImportError:
        rank = 0
        size = 1
        name = socket.gethostname()
        is_mpi = False
    
    return {
        "rank": rank,
        "size": size,
        "name": name,
        "is_mpi": is_mpi
    }

def barrier():
    """
    Safe barrier that works even without MPI.
    """
    try:
        from mpi4py import MPI
        MPI.COMM_WORLD.Barrier()
    except ImportError:
        pass

def print_master(message):
    """
    Prints a message only if the current process is the MPI master (rank 0).
    """
    info = get_mpi_info()
    if info["rank"] == 0:
        print(message)

def get_diagnostics():
    """
    Returns a string with basic HPC diagnostics.
    """
    import psutil
    import platform
    
    info = get_mpi_info()
    physical_cores = psutil.cpu_count(logical=False)
    logical_cores = psutil.cpu_count(logical=True)
    
    diag = [
        "=" * 50,
        " MPI & SYSTEM DIAGNOSTICS ",
        "=" * 50,
        f"MPI Rank: {info['rank']} / {info['size']}",
        f"Node Name: {info['name']}",
        f"Platform: {platform.system()} {platform.release()}",
        f"Cores: {physical_cores} Physical / {logical_cores} Logical",
        f"Python: {sys.version.split()[0]}",
        "=" * 50
    ]
    return "\n".join(diag)
