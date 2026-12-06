# PFNK

## Recommended Usage

Open a Miniconda environment that you want to install PFNK into:

```bash
conda activate your_environment
```

Navigate to the PFNK repository folder (the folder containing this README and `pyproject.toml`):

```bash
cd /path/to/PFNK
```

Install PFNK into that environment:

```bash
python -m pip install -e .
```

You can omit the `-e` flag, but using it allows you to pull changes to the library and have them apply automatically without reinstalling PFNK.

## Importing PFNK

For example:

```python
from PFNK.plotting import PlotHelper
```

## Jupyter Notebooks

When using Jupyter Notebooks, it may be advantageous to add the following at the start of the notebook:

```python
%load_ext autoreload
%autoreload 2
```

This removes the need to restart the kernel if you change the PFNK files.

---

Please let me know if you find any mistakes or encounter any errors with PFNK.