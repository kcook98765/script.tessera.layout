# Working on Tessera Home

- This checkout is the Kodi companion `script.tessera.layout`; `addon.xml` is at the Git root. Keep the add-on ID, attributed artwork, and legal notices intact.
- Treat the [companion/skin interface](docs/COMPATIBILITY.md) as a paired contract. Coordinate version and contract changes with `skin.tessera` and keep Kodi Omega as the runtime target. Piers static checks do not qualify a runtime.
- Use `python3 -B tools/package.py --check` for the standalone check. For interface or version changes, also run the [paired check](docs/DEVELOPMENT.md) against the matching skin checkout. Keep the historical tests and assembler under `integration/` in their original relative layout.
- Keep end-user installation and support information in `README.md`; development tooling and notes stay out of install archives.
