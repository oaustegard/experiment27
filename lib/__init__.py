"""Helpers shared by two or more experiments. Code earns a place here only once a second experiment needs it.

Experiment scripts are not a package, so put the repo root on sys.path first:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))   # <bucket>/<id>/script.py -> repo root
    from lib.paths import experiment, here
"""
