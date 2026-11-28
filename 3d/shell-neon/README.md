# Neon Circuit · DS5Dongle BL616 V1 shell

Pearl-white top shell, midnight-blue base and an ice-blue status window. The
magenta circuit lines and the orange-pink tail stripe on the top shell take their
hues from seaside neon and sunset, keeping the original DS5 wordmark. The colour
fill is only a preview; the real part can have the top grooves filled in. V1 still
has a single status LED.

| Item | First-off dimensions (mm) |
| --- | --- |
| PCB outline | 20.701 × 44.704, 1.51 thick |
| Shell, excluding USB and the protruding light guide | 49.7 long × 30.8 wide × 10.6 high |
| USB-A exposed outside the shell | 12.785 |
| Pair-button guide hole / button stem | Ø4.60 / Ø4.24 |
| LED window / light-guide stem | Ø3.14 / Ø2.88 |
| Module top face to shell inner top | 0.845; rear end must use a non-metallic shell |

## Files

- `DS5Dongle-V1-Neon-Circuit.step`: assembly of PCB, top shell, base, button cap
  and light guide. Colour fills in the view are decorative only and are not
  separate parts.
- `print-top.stl`, `print-base.stl`, `print-pair-button.stl`,
  `print-status-lens.stl`: four print-ready parts, units in mm, all resting on Z=0.
  Print the top and bottom shells and the small parts separately.
- `build_shell.py`: CadQuery modelling source; loads the original PCB STEP from the
  parent directory. `--render` also regenerates `neon-circuit-preview.png`.
- `fit-check.json`: envelope dimensions and solid interference results in the
  original coordinate system.

## Printing and test fitting

1. For a first part use 0.16–0.20 mm layer height and three perimeters. Print the
   top and bottom shells first; check in the slicer whether the top chamfers,
   lettering grooves and small-part steps need local supports. The transparent
   light guide can be printed separately in clear material, or left out to watch
   the bare LED. The top grooves can be filled with colour. Avoid metallic paint,
   metal fill or metal tape near the rear of the module.
2. Insert the button cap from inside the top shell and push the light guide in
   from the outside; a small drop of glue on the rim is enough. Place the PCB on
   the four supports in the base with USB facing forward. Close the top shell and
   secure it with four M2 × 6 plastic self-tapping screws from the bottom. Choose
   screw heads smaller than 3.88 mm in diameter and no taller than 1.55 mm; check
   the thread fit on the first part rather than forcing it.
3. Confirm the USB is fully inserted, the neighbouring ports are usable, the
   button springs back and is not permanently pressed, and the LED is visible.
   Check that the PCB supports do not press on solder or components, then compare
   the controller link behaviour with the shell open and closed.

All four printed parts were checked as closed meshes; the assembly has no volume
overlap with the board, switch, LED, USB plug or module in the input model. The
input STEP **does not include the H1 pin header**, and some small components and
full lead geometry are missing. If the real board has H1 fitted, adjust the top
shell to the actual height; no physical test fit or wireless verification was
performed. This design targets only the supplied V1 STEP.
