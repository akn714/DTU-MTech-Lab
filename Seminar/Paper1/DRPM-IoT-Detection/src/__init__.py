"""
DRPM-IoT-Detection
==================
Scaled-down implementation of:

    H. Qiao, B. Novikov, J. O. Blech,
    "Concept Drift Analysis by Dynamic Residual Projection for Effectively
     Detecting Botnet Cyber-Attacks in IoT Scenarios",
    IEEE Transactions on Industrial Informatics, vol. 18, no. 6, pp. 3692-3701,
    June 2022.  doi: 10.1109/TII.2021.3108464

This is an academic, reduced-scope re-implementation: Bot-IoT 5% subset,
one lightweight 1D CNN classifier, simulated concept drift, and a simplified
Dynamic Residual Projection Method (DRPM) drift detector.
"""

__version__ = "1.0.0"
