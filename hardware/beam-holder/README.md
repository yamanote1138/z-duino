# Beam holder

Two little lineside cabinets that hold the IR emitter and receiver across the track. Design notes: [docs/superpowers/specs/2026-11-30-beam-holder-design.md](../../docs/superpowers/specs/2026-11-30-beam-holder-design.md).

## Print (PLA, 0.4 mm nozzle)

| File | How many | Notes |
|---|---|---|
| `stl/beam-holder-base.stl` | 1 | Plate down, no supports. 0.2 mm layers or finer. |
| `stl/roof-gap-0.05.stl`, `-0.10`, `-0.15` | 1 each, first time | Test fits. Print 2 of whichever clicks nicely. |
| `stl/led-bend-gauge.stl` | 1 | Flat side down. |

If the floor holes or windows come out tight, open them with a pin vise (1.0 mm and 3.3 mm).

## Fit an LED

1. Lay it in the gauge, rim against the stop, flat facing the side the cradle's flat is on.
2. Bend both legs down over the edge, then trim them flush with the bottom of the gauge.
3. Drop it into the cabinet, legs through the floor holes.
4. Tin the wire and leg tips, tack them together fast, heat shrink over each.
5. Wires back into the conduit groove, down into the plate slot, kapton over the slot.
6. Click the roof on.

## Change something

Every size is a constant at the top of `beam_holder.py`. Edit and rebuild:

```bash
uv run hardware/beam-holder/beam_holder.py
```
