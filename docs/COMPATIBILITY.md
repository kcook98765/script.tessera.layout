# Companion and skin compatibility

Tessera Skin Companion (`script.tessera.layout`, displayed in Kodi as **Tessera Home**) and Tessera Skin (`skin.tessera`) form the **0.8.7 ALPHA** pair for **Kodi 21 (Omega)** only. Paired verification requires both manifest versions and the skin’s required companion import to match. The companion uses Kodi’s embedded Python and WindowXML APIs. Python and Pillow used for development checks are separate from the Kodi runtime; static checks on Kodi 22 (Piers) do not qualify it for runtime use.

## Invocation and library context

| Entry point | Contract |
| --- | --- |
| `RunScript(script.tessera.layout)` | Opens the native `TesseraHome.xml` launcher. The executable is also available from Program add-ons. |
| `RunScript(script.tessera.layout,auto)` | Skin Home’s deferred launch. It requires active window ID `10000` and skin ID `skin.tessera`. The foreground is checked again before showing the launcher. |
| `RunScript(script.tessera.layout,add-info,item)` | Exact two-argument route for the current item in the topmost video information dialog (`movieinformation`). |
| `RunScript(script.tessera.layout,add-info,actor)` | Exact two-argument route for a selected cast name from container `50`; the companion verifies that name against the current item’s cast. |
| `kodi.context.item` → `add_to_tessera.py` | Uses Kodi’s `sys.listitem`, the native library window and folder, the matching info tag, and a fresh library lookup. The skin identity gate uses control `9846`; the script separately checks the active skin. |

The two `add-info` routes dispatch before taking the launcher guard; never pass a title, name, path or DB ID in `RunScript` arguments. All Add to Tessera routes require `skin.tessera` active and `script.mosaic.layout` disabled, and cannot write while the launcher is busy. The context extension is scoped to supported native `videodb://` and `musicdb://` items. Plugin rows and unsupported list items are not context sources. Library IDs are used to verify a selection at runtime; saved media references use validated metadata and stable identifiers instead of raw Kodi DB IDs or file paths.

## Window properties and startup

| Scope | Name | Role |
| --- | --- | --- |
| Home (`10000`) | `TesseraActive` | Re-entry and write guard. Set to `true` on launch; kept through the native handoff and cleared in `finally`. |
| Home (`10000`) | `Tessera.ReturnKey` | Tile key for focus restoration when returning from a native destination. |
| Home (`10000`) | `Tessera.CanvasSession.<hash>` | Session-only page/focus state scoped to the canvas path, whose SHA-256 prefix supplies `<hash>`. |
| Home (`10000`) | `Tessera.Startup` | The skin supplies the `pending` marker; a qualifying automatic launch consumes it as `spent`. It stays spent even if the splash is blocked. |
| Launcher XML window | `Tessera.Launcher`, `Tessera.StartupOverlay` | Private foreground ownership marker and transient splash texture. Other `Tessera.*` properties on this window are renderer state for the companion’s XML. |
| Native select dialog rows | `Tessera.VisualSelector` and `Tessera.VisualSelector.*` | A marker (`1`) and optional preview fields consumed by the skin’s `Includes_DialogSelect.xml`. These are list-item properties, not Home state. |

Only a qualifying automatic launch can show `special://skin/resources/splash.png`, and only after the launcher owns the foreground. The overlay times out after about 1.2 seconds and is dismissed by directional, Select or Back input. Playback, `Skin.HasSetting(Tessera.DisableStartupSplash)`, and reduced motion suppress the overlay. Keep the skin Home launch gate, startup markers and companion cleanup aligned.

## Saved layout

`CanvasStore` writes `canvas-v5.json` in the current profile’s companion add-on data. The UTF-8 document has `version`, `pages`, `active`, `reduced_motion`, and `wrap`. There are one to eight pages. Each page supplies `id`, `name`, `tiles`, `specs`, `background`, `defaults`, and `focus`. Placements have `key`, `x`, `y`, `width`, and `height` on a non-overlapping 4×4 grid. Custom keys (`tile-` plus 32 lowercase hex digits) are unique across the canvas and require a spec with `content`, `action`, and `appearance`. Built-in shortcut keys come from `resources/lib/layout.py`. Read `resources/lib/canvasstore.py` and `resources/lib/grid.py` for the authoritative validation rules.

The store reads canvas schema versions 3–5, can fall back to backups and legacy grids, and writes the current schema atomically with revision checks. Browsing does not rewrite legacy files. Import from Mosaic is an explicit copy in the active profile; it preserves Mosaic data and refuses to replace existing Tessera settings or layouts. Coordinate any future schema change with migration and paired integration coverage.
