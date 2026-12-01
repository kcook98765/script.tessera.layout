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

The automatic **Companion check** workflow runs on pushes and pull requests regardless of repository visibility. While the companion repository is private, the **Paired check** job is skipped; use the local paired check above. Once audited, make the skin repository public before the companion so the public skin checkout is available as soon as the job can run.

On the public companion repository, **Paired check** tests each pull request’s merge commit and each push to `main` against `kcook98765/skin.tessera` `main`. Keep skin `main` compatible with companion `main`: the paired check requires the same manifest version and matching skin dependency. To check a coordinated change before it reaches `main`, use **Actions → Paired check → Run workflow** and enter both candidate refs explicitly (branch, tag, or commit SHA). For qualification, use exact tags or commit SHAs. The workflow uses pinned checkout and Python setup actions, the standard Actions token with `contents: read`, and public read access for the skin. Checkout credentials are not persisted.

## Coordinating future versions

Keep the 0.8.6 baseline frozen. The initial public ALPHA pair uses 0.8.7. Candidate tags identify the reviewed source pair. The public ALPHA is available in the Kodi 21 Omega catalog and as [version-pinned release ZIPs](https://github.com/kcook98765/kcook-lab-repo/releases/tag/tessera-omega-0.8.7-alpha). Both `main` branches are development sources.

For future pairs, update both add-on manifests and the skin’s required `script.tessera.layout` import to the same version, then update the installation docs. If changing the [compatibility contract](COMPATIBILITY.md), update the invoking XML and companion code together and exercise the contract in the paired suite. Run both repository checks, the paired check against the exact candidate refs, and Kodi Omega runtime verification before qualifying a new pair. Static checks are not a Kodi runtime test.

For version bumps, paired checks first use the public peer main when its
manifest version matches. Otherwise they use the peer’s immutable
`candidate/<version>` tag. Create the reviewed pair of candidate tags before
opening the coordinated version-change pull requests.
