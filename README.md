# Quantum clustering with K-means

## Run the local example

From this directory, use Python 3.12. The demonstration needs no packages or network access.

```sh
python QKmeans.py
python -m unittest
```

The script groups six angles into two clusters centered at 0.2 and 2.7 radians. The example computes exact one-qubit state overlap on a classical CPU and updates centers with a circular mean. Use `cluster(angles, k)` for angles between zero and π. It returns labels and centroid angles.

## Original experiments

For the notebooks, install dependencies in a virtual environment and launch Jupyter.

```sh
python -m pip install jupyterlab numpy pandas matplotlib scikit-learn seaborn pillow ucimlrepo qiskit pylatexenc
python -m jupyter lab
```

| Notebook | Scope and prerequisites |
| --- | --- |
| [Quantum_K_Means.ipynb](notebooks/Quantum_K_Means.ipynb) | Classical and quantum comparisons using Qiskit gates |
| [normal_k_mean.ipynb](notebooks/normal_k_mean.ipynb) | Baseline clustering with online UCI datasets |
| [improving_accuracy.ipynb](notebooks/improving_accuracy.ipynb) | Alternative clustering methods with UCI data |

Saved notebook outputs represent prior runs. The offline tests cover the local demonstration only.
