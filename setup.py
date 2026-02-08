from setuptools import setup, find_packages

setup(
    name="mpi-testing",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "mpi4py",
        "psutil",
    ],
    py_modules=["run_mpi"],
    entry_points={
        "console_scripts": [
            "mpi-run=run_mpi:run_mpi",
        ],
    },
    author="Dev",
    description="A collection of tools and examples for MPI testing in Python",
    python_requires=">=3.6",
)
