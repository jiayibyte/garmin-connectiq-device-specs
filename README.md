# Garmin Connect IQ Device Specs Reference (177 Devices)

Open MIT reference dataset of **177 Garmin Connect IQ devices** (149 smartwatches + 28 Edge cycling computers & handheld GPS units) covering display technology (`AMOLED`, `Color MIP`, `Monochrome MIP`), screen shape, pixel resolution, WatchFace memory budgets (`mem_kb`), subscreen flags, and Connect IQ API levels — maintained by **[WristDial](https://wristdial.com)**.

## Dataset Summary

| Metric | Value |
| :--- | :--- |
| Total Devices | **177** (`data/garmin_devices_177.json`, `data/garmin_devices_177.csv`) |
| Detailed 27-Watch Hardware Comparison | `data/garmin_watches_27_specs.json` |
| Screen Technologies | `Color MIP`: 82, `AMOLED`: 57, `LCD`: 28, `Monochrome MIP`: 10 |
| Screen Shapes | `round`: 131, `rectangle`: 39, `semi_octagon`: 7 |
| License | MIT |

## Interactive Tools & Pure-Free Catalog (Zero Login / Zero Upload)

Built on top of this dataset at **[wristdial.com](https://wristdial.com)**:

- **1,193 Pure-Free Garmin Watch Faces & Offline Apps** (738 watch faces + 455 offline apps across 177 devices in 28 languages): [https://wristdial.com](https://wristdial.com)
- **27-Watch Hardware Comparator**: [https://wristdial.com/compare/](https://wristdial.com/compare/)
- **Zero-Upload Local Browser Tools** (`.FIT` activity inspector/trimmer, Douglas-Peucker GPX route simplifier, 5-zone HR race pace band generator, AMOLED `<10%` OPR burn-in checker, battery estimator): [https://wristdial.com/tools/](https://wristdial.com/tools/)
- **In-Browser Watch Face Studio**: [https://wristdial.com/studio/](https://wristdial.com/studio/)
- **Free Offline Garmin Maps Hub**: [https://wristdial.com/maps/](https://wristdial.com/maps/)
- **Open-Source AI Watchface Builder Skill** (for Claude Code, Codex & Gemini coding agents): [https://wristdial.com/ai-watchface-skill/](https://wristdial.com/ai-watchface-skill/)
- **Community Mirrors, Technical Guides & Interactive Demos**: See [RESOURCES.md](./RESOURCES.md) for static dataset mirrors, technical write-ups, archival DOI references, and interactive showcases.

## Quick Sample (`data/garmin_devices_177.csv`)

| ID | Device Name | Family | Screen | Resolution | WF Mem (KB) | API |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `fenix843mm` | fēnix® 8 43mm | fenix | AMOLED | 416x416 | 128 | 6.0 |
| `fenix847mm` | fēnix® 8 47mm / 51mm / tactix® 8 47mm / 51mm / quatix® 8 47mm / 51mm | fenix | AMOLED | 454x454 | 128 | 6.0 |
| `fenix8pro47mm` | fēnix® 8 Pro 47mm / 51mm / MicroLED / quatix® 8 Pro 47mm / 51mm | fenix | AMOLED | 454x454 | 128 | 6.0 |
| `fenix8solar47mm` | fēnix® 8 Solar 47mm | fenix | Color MIP | 260x260 | 128 | 6.0 |
| `fenix8solar51mm` | fēnix® 8 Solar 51mm / tactix® 8 Solar 51mm | fenix | Color MIP | 280x280 | 128 | 6.0 |
| `fenix943mm` | fēnix® 9 43mm | fenix | AMOLED | 416x416 | 128 | 6.0 |
| `fenix947mm` | fēnix® 9 47mm / 51mm | fenix | AMOLED | 454x454 | 128 | 6.0 |
| `fenix9pro43mm` | fēnix® 9 Pro 43mm | fenix | AMOLED | 416x416 | 128 | 6.0 |
| `fenix9pro47mm` | fēnix® 9 Pro 47mm | fenix | AMOLED | 454x454 | 128 | 6.0 |
| `fenix9pro51mm` | fēnix® 9 Pro 51mm | fenix | AMOLED | 466x466 | 128 | 6.0 |
| `fenix9prosolar47mm` | fēnix® 9 Pro Solar 47mm | fenix | Color MIP | 260x260 | 128 | 6.0 |
| `fenix9prosolar51mm` | fēnix® 9 Pro Solar 51mm | fenix | Color MIP | 280x280 | 128 | 6.0 |
| `fenixe` | fēnix® E | fenix | AMOLED | 416x416 | 128 | 6.0 |
| `fenix7` | fēnix® 7 / quatix® 7 | fenix | Color MIP | 260x260 | 128 | 5.2 |
| `fenix7pro` | fēnix® 7 Pro | fenix | Color MIP | 260x260 | 128 | 5.2 |

## License

MIT License — free to use in Connect IQ SDK scripts, watch face simulators, compatibility matrices, and sports-tech research. Attribution link to [WristDial (https://wristdial.com)](https://wristdial.com) is appreciated.
