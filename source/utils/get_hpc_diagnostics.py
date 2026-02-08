import os
import psutil
import platform
import multiprocessing


def get_hpc_diagnostics():
    print("=" * 50)
    print(" HPC SYSTEM DIAGNOSTICS ")
    print("=" * 50)

    # 1. OS & Architecture
    print(f"\n[OS INFO]")
    print(f"Platform: {platform.system()} {platform.release()} ({platform.architecture()[0]})")
    print(f"Python Version: {platform.python_version()}")

    # 2. CPU Topology & Hyper-threading
    # logical=False returns physical cores; logical=True returns total threads
    physical_cores = psutil.cpu_count(logical=False)
    logical_cores = psutil.cpu_count(logical=True)

    # If logical > physical, Hyper-Threading/SMT is active
    ht_active = logical_cores > physical_cores
    ht_ratio = logical_cores // physical_cores if physical_cores else 0

    print(f"\n[CPU TOPOLOGY]")
    print(f"Physical Cores: {physical_cores}")
    print(f"Logical Processors (Threads): {logical_cores}")
    print(f"Hyper-Threading Active: {ht_active}")
    if ht_active:
        print(f"Threads per Core: {ht_ratio}")

    # 3. CPU Speed
    freq = psutil.cpu_freq()
    if freq:
        print(f"Current Frequency: {freq.current:.2f} MHz")
        print(f"Max Frequency: {freq.max:.2f} MHz")

    # 4. Memory (Crucial for HPC bandwidth)
    mem = psutil.virtual_memory()
    print(f"\n[MEMORY]")
    print(f"Total RAM: {mem.total / (1024 ** 3):.2f} GB")
    print(f"Available RAM: {mem.available / (1024 ** 3):.2f} GB")

    # 5. HPC / Build Environment Variables
    print(f"\n[HPC/BUILD ENVIRONMENT]")
    hpc_keys = ['MSMPI_BIN', 'MSMPI_INC', 'VCINSTALLDIR', 'PATH', 'OMP_NUM_THREADS']
    found_env = False
    for key in hpc_keys:
        val = os.environ.get(key)
        if val:
            found_env = True
            # Shorten long paths for readability
            display_val = (val[:75] + '...') if len(val) > 75 else val
            print(f"{key}: {display_val}")

    if not found_env:
        print("No specific HPC/MSVC environment variables detected in current shell.")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    get_hpc_diagnostics()