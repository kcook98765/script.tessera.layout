# Development and verification

From the companion Git checkout, with Python 3.12 and Git:

```sh
python3 -B tools/package.py --check
python3 -B tools/package.py --output-dir dist
```

The standalone check needs only Python’s standard library. It validates the manifest and its assets, legal files, and Python syntax, then builds and verifies two install ZIPs with the same SHA-256. The packaging command writes `script.tessera.layout-<version>.zip` and prints its checksum. A Kodi install ZIP has `script.tessera.layout/addon.xml` directly under its single add-on directory.

## Paired check

Use the exact companion and skin Git checkouts you want to verify:

```sh
python3 -m pip install -r integration/requirements-dev.txt
python3 -B integration/run.py --companion . --skin ../skin.tessera
```

Both commands use on-disk checkout contents: tracked and non-ignored untracked files, minus Git `export-ignore` rules. This includes local edits for pre-commit verification. The runner copies the installable files, the historical tests and tooling, and the editable brand source into a temporary recreation of the original tree. It runs the original `tools/package.py --check`, which validates the matched manifests, runs all 237 historical tests, and compares two builds of both add-ons. The temporary tree is discarded afterward. For reproducibility across machines, use the same Python and compression library versions.

The automatic **Companion check** workflow needs no secrets. The manual **Paired check** workflow takes a companion ref and a skin ref (both default to `main`). For a private skin checkout, configure the optional repository Actions secret `TESSERA_READ_TOKEN` with **Contents: read** access to `kcook98765/skin.tessera`; the default workflow token is scoped to the companion repository.

## Coordinating future versions

Update both add-on manifests and the skin’s required `script.tessera.layout` import to the same version, then update the installation docs. If changing the [compatibility contract](COMPATIBILITY.md), update the invoking XML and companion code together and exercise the contract in the paired suite. Run both repository checks, the paired check against the exact candidate refs, and Kodi Omega runtime verification before qualifying a new pair. Static checks are not a Kodi runtime test.
