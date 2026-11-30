# Beam holder

Two little lineside cabinets that hold the IR emitter and receiver across the track. Design notes: [docs/superpowers/specs/2026-11-30-beam-holder-design.md](../../docs/superpowers/specs/2026-11-30-beam-holder-design.md).

## Print (PLA, 0.4 mm nozzle)

| File | How many | Notes |
|---|---|---|
| `stl/beam-holder.stl` | 1 | Plate with both cabinets, plus two roofs beside it. No supports, 0.2 mm layers or finer. |

If the floor holes or windows come out tight, open them with a pin vise (1.0 mm and 3.3 mm).

## Fit an LED

1. **Bend.** Mark both legs 3 mm behind the back of the rim. Grip them there with needle-nose pliers, jaws on the rim side of the mark, and bend both legs 90° the same way, so they stay side by side. Don't bend any closer to the rim: the epoxy seal can crack.
2. **Clip.** Clip both legs 7 mm below the bend, measured from the outside of the bend. With the LED in the cabinet, that leaves about 1.8 mm of leg under the floor to solder to.
3. **Fit.** Drop it into the cabinet with the rim's flat on the side where the cradle pocket is flat; it won't seat the other way. Legs go through the floor holes.
4. Tin the wire and leg tips, tack them together fast, heat shrink over each.
5. Wires back into the conduit groove, down into the plate slot, kapton over the slot.
6. Click the roof on.

If the roofs jam, set `ROOF_GAP` to 0.15 in `beam_holder.py` and rebuild.

## Change something

Every size is a constant at the top of `beam_holder.py`. Edit and rebuild:

```bash
uv run hardware/beam-holder/beam_holder.py
```
