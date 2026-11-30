# Beam holder design

A 3D-printed holder for the IR beam sensor's emitter and receiver on the Rokuhan loop. Model and STLs live in `hardware/beam-holder/`.

## Why

The beam sits at truck height today, so one pass of the 3-truck loco reads as several dips. The holder puts the beam on the solid side of the body, holds both LEDs dead in line, and stays put on the layout with no glue or screws.

## Goals

- Beam above the trucks and below the windows on the EF210 (Rokuhan T018-4).
- LED domes pointing straight at each other, close enough for a solid signal, clear of the loco.
- Emitter alone on one side; receiver, breadboard and sensor Wemos on the other.
- Emitter wires run under the track in a channel, under kapton.
- Lift the track as little as possible.
- Held upright by the track's weight alone.
- Looks like something that belongs by a railroad.
- An LED is easy to swap if one dies.

Non-goals: working on curves, holding the breadboard or Wemos, fitting 5 mm LEDs.

## Approaches considered

- **Dressing.** Crossing signals (out: crossings run across the track, and there's one on the layout already), catenary mast plus cabinet (nice, but needs a Rokuhan mast's peg measured), twin kaiju (fun, but rough at this size in FDM). **Picked: twin lineside cabinets.**
- **LED legs.** Into a 2-pin socket (dropped: more parts than it's worth), straight out the back wall (shallower, no bending), or **bent down through the floor (picked)**: hidden solder joints, wires stay under the cabinet.

## The design

- **Plate.** 0.8 mm PLA, 12 mm along the track, 47 mm across. It goes under a track joint on a straight, so both pieces lift together and the rails stay level. A 2 mm slot runs right through it from under the emitter cabinet to the open receiver end; the wires lie on the table in the slot under kapton.
- **Cabinets.** Printed in one piece with the plate. 6 mm along the track, 10.5 mm deep, on four 1.2 mm legs, walls 0.8 mm. Fronts sit 10 mm from the track center (the roadbed is 16 mm wide and the user says nothing on the loco is wider). Receiver is the emitter turned 180°.
- **Beam.** 15.3 mm above the table: 0.8 plate + 6 mm roadbed to railhead + 8.5 mm above the railhead.
- **LED (3 mm).** Lies on its side in a saddle cradle, dome 0.3 mm behind a 3.3 mm window. The rim sits in a pocket that sets its depth; the pocket has a flat, so the LED only fits one way round.
- **Legs.** Straight back 3 mm from the rim (the minimum LED makers allow), bent 90° down through two 1.0 mm floor holes, clipped 7 mm below the bend so 1.8 mm pokes out under the floor. Bend and clip by hand with pliers, using the README instructions; no gauge.
- **Wires.** Tack-soldered to the leg tips under the floor, heat shrink on each. They run back to an open conduit groove up the cabinet's back, down into the plate slot, and out the receiver end to the breadboard with the receiver's pair.
- **Roof.** Separate part, printed upside down. A 1 mm rim drops inside the walls; a bump on each long side clicks into a dimple. A tab rests on the LED to keep it seated. Printed at a 0.10 mm gap, two of them beside the base in one STL; 0.15 is the fallback if it jams.

## Constraints

- PLA, FDM, 0.4 mm nozzle. Solder fast: tin both sides first, a one-second touch, tweezers on the leg as a heat sink.
- 28 AWG wire ideally 0.8 mm across or less to sit flush in the plate; a little over just bulges the kapton.
- Must go on a straight: on curves the loco's ends swing out.

## Calls made without measuring

All in the constants at the top of `beam_holder.py`, so changing one and rerunning rebuilds every STL:

- Roadbed 6 mm to railhead, 16 mm wide (user's numbers).
- Beam 8.5 mm over the railhead, from the EF210 prototype at 1:220.
- Standard 3 mm LED: 3.0 body, 3.8 rim, 1.0 rim thick, 5.3 rim to tip, 2.54 leg pitch.

## Checked

Built with manifold3d. A modeled LED sits in each cabinet with zero overlap, collides when flipped the wrong way or dropped 0.2 mm, and the beam path between windows is clear. The roof seats with zero overlap at 0.05, 0.10 and 0.15 mm gaps.
