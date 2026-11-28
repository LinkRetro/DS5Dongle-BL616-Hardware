# DS5Dongle-BL616-V1 · Open Hardware

![DS5Dongle-BL616-V1 product photo](images/product-black-white.jpg)

<p align="center"><em>DS5Dongle-BL616-V1 &middot; black / white shells &middot; single status LED</em></p>

DS5Dongle-BL616-V1 is a USB receiver that lets a **PS5 DualSense / DualSense Edge
controller work wirelessly on a PC** while keeping haptics, adaptive triggers,
the light bar and the controller's own audio.

This repository contains the complete hardware package for the **V1** board
(single-colour status LED): Gerber, bill of materials, production
files, 3D shells and printable parts — **everything needed to build one yourself**.

> **Scope of this repository**: hardware design and manufacturing data only.
> Firmware sources and the web configurator live in a separate repository.

> **V1 only.** V1.2 (RGB LED, 40-component KiCad design, 8 kHz) is not included here.

---

## 1. Version mapping

| Version | Description | In this repository |
|---|---|---|
| **V1** | First PCB revision, EasyEDA Pro design, 2-layer, single-colour status LED | ✅ |
| **v1.1 panel** | Electrically identical panel revision: R3 moved from the bottom to the top layer, netlist unchanged | ✅ (production files in `fabrication/`) |
| V1.2 / V1.3 | RGB LED, native KiCad design, more components | ❌ not included |

V1 and v1.1 share the same firmware (`-v1` build target); no separate firmware is needed.

---

## 2. Key specifications

| Item | Value |
|---|---|
| PCB size | **20.70 × 44.70 mm** (per Gerber board outline) |
| Layers | **2** (F.Cu / B.Cu) |
| MCU module | **Ai-M62-12F** (Bouffalo Lab BL616, Wi-Fi 6 + BLE 5.3) |
| USB | USB-A male plug (USB-212-BCW), plugs straight into the PC |
| Power | AMS1117-3.3S LDO |
| Status LED | Single red SMD LED (GPIO27, active low) |
| Button | One tactile switch (BOOT / controller switch) |
| Wireless | Bluetooth Classic (BR/EDR) to the controller |
| Firmware tag | `LCT616-DS5 3.18H-oc115-v1` and later |

---

## 3. Repository layout

```
.
├── README.md                 This file
├── BOM.csv                   DIY bill of materials (with LCSC part numbers)
├── LICENSE-CERN-OHL-P-2.0.txt
├── gerber/                   Fabrication Gerber (drills, paste, flying-probe points)
├── fabrication/              BOM, pick-and-place map, stencil, Pick&Place, change notes
├── source/                   KiCad project (converted from the EasyEDA Pro project)
├── 3d/
│   ├── DS5Dongle-BL616-V1.STEP        PCB assembly 3D model (with components)
│   ├── shell/                         Official shells
│   │   ├── DS5Dongle-BL616-V1-up.stl           Top shell, print-ready
│   │   ├── DS5Dongle-BL616-V1-down.stl         Bottom shell, print-ready
│   │   └── DS5Dongle-BL616-P2S-DS5-Honeycomb-Vent.step   Full assembly with honeycomb vent
│   └── shell-neon/                    Neon Circuit colour variant
│       ├── print-top.stl / print-base.stl / print-pair-button.stl / print-status-lens.stl
│       ├── DS5Dongle-V1-Neon-Circuit.step
│       ├── neon-circuit-preview.png
│       ├── build_shell.py / render_shell.py (CadQuery sources)
│       ├── fit-check.json (interference check)
│       └── README.md (print and assembly notes)
└── images/
    ├── product-black-white.jpg        Product photo (black / white)
    ├── diy-kit.png                    Four-step DIY overview
    ├── web-firmware-update.png        Web-based firmware update panel
    ├── DS5Dongle_EN.png               Product render
    ├── promo-hero.png                 Marketing hero image
    └── pcb/                           PCB front/back photos (white background)
```

> **About the original EasyEDA project**: the `.eprj2` file is a SQLite database
> that also contains designer and team account metadata, so it is not published
> here. Reproducing the board only needs the Gerber, the BOM and the KiCad project.

---

## 4. Bill of materials (DIY)

![PCB front and back](images/pcb/pcb-overview.jpg)

*Left: component side (Ai-M62-12F module, LDO, button, passives) — right: solder
side (V1.1 silkscreen with GND / BOOT / EN / RX / TX / 3.3V pads). Full-size
photos: [`images/pcb/top.png`](images/pcb/top.png) and
[`images/pcb/bot.png`](images/pcb/bot.png).*

A ready-to-order list is in [`BOM.csv`](BOM.csv) (UTF-8, with LCSC part numbers).

| Ref | Qty | Part | Package | Order code | LCSC |
|---|---|---|---|---|---|
| U1 | 1 | Ai-M62-12F (BL616) module | WIRELM-SMD_AI-M62-12F | Ai-M62-12F | `C22365143` |
| U3 | 1 | 3.3 V LDO | SOT-89-3 | AMS1117-3.3S | `C347256` |
| USB1 | 1 | USB-A male, mid-mount | USB-A-SMD | USB-212-BCW | `C720521` |
| SW1 | 1 | Tactile switch | SW-SMD_3.9×3.0 | TS-1088-AR02016 | `C720477` |
| LED1 | 1 | Red LED | 0805 | YLED0805R | `C19171391` |
| R1 | 1 | 1 kΩ | 0805 | FRC0805J102TS | `C2907295` |
| R2 | 1 | 10 kΩ | 0805 | FRC0805J103TS | `C2930231` |
| R3 | 1 | 0 Ω | 0402 | FRC0402P000TS | `C2906877` |
| C1, C9 | 2 | 10 µF / 25 V | 0805 | FCC0805X106K250FT | `C5137488` |
| C2 | 1 | 100 nF / 50 V | 0805 | FCC0805B104K500DT | `C5137467` |
| H1 | 1 | 1×6P 2.54 mm header | THT | PZ254V-11-06P | `C492405` |

> H1 is **optional**: used only for serial flashing/debugging. The board works
> without it — the firmware can be flashed over USB.
> Antenna note: do not pour copper or place metal under the module antenna area,
> and keep the matching part of the shell non-metallic.

---

## 5. Fabrication

1. Upload `gerber/BL616_Gerber_PCB1_2026-09-25.zip` to JLCPCB or any PCB house:
   **2 layers, 1.6 mm thick, HASL or ENIG**, board outline 20.70 × 44.70 mm.
2. For assembly use the BOM in `fabrication/` plus
   `fabrication/PickAndPlace_PCB1_2026_10_27.xlsx`; the placement map is
   `fabrication/pick-and-place-map-BL616-DS5-Dongle.pdf`.
3. Stencil: `fabrication/stencil-BL616-DS5-Dongle.zip`.
4. The v1.1 panel differs from V1 only in **R3 moved from the bottom to the top
   layer**; electrically identical.

---

## 6. 3D shells and printing

### 6.1 Official shells (top / bottom)

| File | Purpose |
|---|---|
| `3d/shell/DS5Dongle-BL616-V1-up.stl` | Top shell, slice and print |
| `3d/shell/DS5Dongle-BL616-V1-down.stl` | Bottom shell, slice and print |
| `3d/shell/DS5Dongle-BL616-P2S-DS5-Honeycomb-Vent.step` | Full honeycomb-vent assembly (with PCB locating features) |

Printing: PLA/PETG, 0.16–0.20 mm layer height, 3 perimeters; add local supports
for the honeycomb vents and lettering grooves if your slicer shows overhangs.
**The module antenna side must use non-metallic material.**

Shell colour follows the filament; the product ships in **black / white**
(see the photo at the top): matte black PLA for black, natural-white or light-grey
PETG for white.

### 6.2 Neon Circuit variant

`3d/shell-neon/` provides an alternative colour-way shell (4 printed parts:
top shell, base, button cap, LED light guide) with CadQuery sources and
interference-check data. Printing and assembly details are in
[`3d/shell-neon/README.md`](3d/shell-neon/README.md).

![Neon Circuit shell](3d/shell-neon/neon-circuit-preview.png)

---

## 7. DIY assembly steps

1. **Order parts** from [`BOM.csv`](BOM.csv) (module, LDO, USB plug, switch, LED,
   resistors and capacitors); fabricate the PCB from `gerber/`; print the shells
   from `3d/shell/`.
2. **Solder / reflow**: the USB-A plug is a **mid-mount** part — check orientation.
   The module is a castellated/SMD package; a stencil plus hot air or reflow is
   recommended. Solder the module first, then the passives, then the USB plug.
3. **Inspect**: compare against the photos in `images/pcb/` for component
   orientation and joints; before power-up, check with a multimeter that 3V3 is
   not shorted to ground; the LED should light after power-up.
4. **Flash firmware**:
   - Option A (recommended): hold BOOT while plugging in to enter download mode,
     then flash `boot2` + partition table + application firmware with the
     official flasher;
   - Option B: with working firmware, use the web page "Firmware update" to flash
     the application firmware only.
5. **Assemble**: seat the PCB in the bottom shell with USB facing forward; close
   the top shell; secure with M2×6 self-tapping screws (fit the light guide and
   button cap according to the chosen shell).
6. **Verify**: the PC should show "Wireless Controller"; hold PS + Create on the
   controller to pair; the LED goes solid when connected.

> More assembly and printing notes are in `3d/shell-neon/README.md` and
> `fabrication/change-notes-v1.1.txt`.

---

## 8. Firmware and configuration

This repository contains hardware only; firmware sources and the web configurator
are in a separate repository.

**Firmware updates run in the browser — no desktop tool required:**

1. Open <https://www.linkretro.com/tools/DS5Dongle/index.html> in Chrome or Edge.
2. Click **Connect** and pick the receiver.
3. Go to the **Firmware** tab, choose the target board (**V1 · Single LED**), pick
   the version and press **Reinstall current version**.
4. Wait for the transfer to finish, then replug the receiver once.

Pairing and settings are kept across an update; the controller reconnects by itself.

![Web firmware update panel](images/web-firmware-update.png)

- V1 firmware (`-v1` build target): see `firmware/v1/` in the main project repository
- Web configurator: <https://www.linkretro.com/tools/DS5Dongle/>
- Firmware tag: `LCT616-DS5 3.18H-oc115-v1` and later


---

## 9. Licence

This hardware design is released under the **CERN Open Hardware Licence Version 2 –
Permissive (CERN-OHL-P-2.0)**.

```
SPDX-License-Identifier: CERN-OHL-P-2.0
Copyright (C) 2026 LinkRetro
```

The full licence text is in [`LICENSE-CERN-OHL-P-2.0.txt`](LICENSE-CERN-OHL-P-2.0.txt).

In short: you may use, modify, manufacture and sell hardware based on this design;
modified designs do not have to be published, but you **must keep the copyright and
licence notices** and there is **no warranty**. The licence text governs.

---

## 10. Trademarks and disclaimer

- "PlayStation", "PS5" and "DualSense" are trademarks of Sony Interactive
  Entertainment Inc. This is a third-party compatible accessory and is
  **not affiliated with or licensed by Sony**.
- The design is provided as-is, with no guarantee of manufacturing yield,
  assembly results or compatibility.
