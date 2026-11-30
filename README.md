# Tessera Home companion

Your media, your mosaic

Tessera Home lets you build and edit the Tessera skin’s tile-based home screen with a directional remote. Open **Home**, then press Up from the top row and select **Edit Home** to move or resize tiles, add library shortcuts, and manage pages.

## Install on Kodi 21 (Omega)

Tessera 0.8.7 is the initial public **ALPHA** for **Kodi 21 (Omega) only**. Once it appears in the Omega catalog, install the **Tessera** skin from **kcook-lab-repo**. Kodi installs **Tessera Home** automatically as a skin dependency.

If **kcook-lab-repo** is already installed, skip to step 3.

1. Open **Settings → File manager → Add source**. Enter `https://kcook98765.github.io/kcook-lab-repo/` and name the source **kcook-lab-repo**.
2. Open **Add-ons → Install from zip file → kcook-lab-repo** and select the repository installer ZIP (`repository.ai.kodi-0.1.1.zip`, or the current installer shown there).
3. Open **Install from repository → kcook-lab-repo → Look and feel → Skin**, select **Tessera**, then choose **Install**.

If Kodi prompts for **Unknown sources** when you install a ZIP, enable it to complete the ZIP installation and restore your previous setting afterward. To activate Tessera, open **Settings → Interface → Skin** and select **Tessera**.

### Manual alternative: Download ZIP from `main`

For a development snapshot, select `main` and choose **Code → Download ZIP** in each source repository, or use the downloads below. Check that the companion and skin versions match. Leave the ZIPs as downloaded and use Kodi’s **Add-ons → Install from zip file** in this order:

1. [Tessera Home companion — Download ZIP](https://github.com/kcook98765/script.tessera.layout/archive/refs/heads/main.zip)
2. [Tessera skin — Download ZIP](https://github.com/kcook98765/skin.tessera/archive/refs/heads/main.zip)

Candidate tags pin source snapshots for qualification. The **kcook-lab-repo** Omega catalog is the public ALPHA channel, and the `main` ZIPs are moving development snapshots that can differ from it.

See the [Tessera skin repository](https://github.com/kcook98765/skin.tessera) for everyday use and skin settings.

## Importing a legacy Mosaic layout

Disable the old **Mosaic Home** add-on to use **Add to Tessera** in the library. To copy a Mosaic layout in the current Kodi profile, use **Edit Home → Canvas → Import Mosaic layout** before saving a new Tessera layout. Import leaves the original Mosaic layout in place and won’t replace existing Tessera settings or layouts. Upgrades from earlier Tessera versions can read their existing layouts.

For help or bug reports, use the [Tessera skin issue tracker](https://github.com/kcook98765/skin.tessera/issues). See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for licensing and artwork attribution.
