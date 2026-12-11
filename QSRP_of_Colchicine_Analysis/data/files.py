"""
Location of data files
======================

Use as ::

    from QSRP_of_Colchicine_Analysis.data.files import *

"""

__all__ = [
    "MDANALYSIS_LOGO",  # example file of MDAnalysis logo
]

import importlib.resources

data_directory = importlib.resources.files("QSRP_of_Colchicine_Analysis") / "data"

MDANALYSIS_LOGO = data_directory / "mda.txt"
