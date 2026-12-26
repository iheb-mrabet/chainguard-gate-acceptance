# ChainGuard gate acceptance

Synthetic test fixture for independently reviewing the ChainGuard GitHub required-status gate and open-PR AI remediation flow. This is not a deployable service. The default branch contains a safe parser; intentionally unsafe changes belong only in the acceptance PR. Never merge an unsafe fixture into main.

The pinned typing-extensions dependency is included to provide a resolved dependency inventory for SCA. The fixture itself uses only the Python standard library.

Run the contract suite with `python -m unittest discover -s tests`.
