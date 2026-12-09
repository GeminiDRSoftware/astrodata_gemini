"""Archive paths (processing tags) of reduced files.

The archive can hold several versions of a reduced file under one filename,
distinguished by a processing tag, which is the path in the archive URL.
Downloading such a file requires ``/file/<path>/<filename>``.  A URL without
the path only works as long as no second file with that name exists.

Raw files do not need an entry.  Reduced files with an entry here are
downloaded from the exact version named here, so that the expected values in
the lookup tables stay valid.
"""

ARCHIVE_PATHS = {
    "S20251207S0094_flat.fits": "GMOS-S_IMFLAT-1",
    "S20261001S0185_bias.fits": "GMOS-S_BIAS-1",
}
