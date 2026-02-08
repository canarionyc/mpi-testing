# MPI Testing in Python

This project provides examples and tools for testing MPI (Message Passing Interface) with Python using `mpi4py`.

## Requirements

- Microsoft MPI (MS-MPI) installed on Windows.
- Python packages:
  ```bash
  pip install -r requirements.txt
  ```

## Running MPI Scripts

A helper command `mpi-run` is provided to simplify running Python scripts with `mpiexec`.

### Installation

To make the `mpi-run` command available globally in your environment, install the project in editable mode:

```bash
pip install -e .
```

### Using the MPI Runner

You can run any MPI-enabled Python script using:

```bash
mpi-run path/to/script.py [options]
```

Or if not installed:

```bash
python run_mpi.py path/to/script.py [options]
```

**Options:**
- `-n`, `--np`: Number of processes to launch. Defaults to the number of logical cores on your machine.
- `-l`, `--lines`: Prefix each line of output with the process rank.
- `-o`, `--output`: Path to a file to save the output.
- `--args`: Any remaining arguments will be passed directly to the Python script.

**Example:**
```bash
python run_mpi.py examples/mpi_hello.py -n 4 -l
```

### Using the Batch Shortcut (Windows)

A batch script is also available in the `scripts` folder:

```cmd
scripts\run_mpi.bat examples\mpi_hello.py 4
```

## Examples

- `examples/mpi_hello.py`: A basic "Hello World" that identifies each process and its core.
- `examples/mpi_test.py`: Basic rank and size reporting.
- `examples/mpi_core_map.py`: Demonstrates `scatter` and `gather` operations.
