# AGRISEED — Precision Seed Dispersal UAV

> Agricultural engineering R&D concept for programmable, motion-synchronised seed placement.

**Maturity:** Concept + preliminary CAD + software simulation scaffold. No flight-tested prototype, measured performance claim, or patentability opinion is implied.

AGRISEED is a modular UAV payload concept for a user-defined field boundary, row spacing and along-track spacing. It combines a seed-specific metering cartridge, distance-based release triggering, seed-passage sensing and fault interlocks. The aircraft flight controller remains responsible for flight safety.

## Repository contents
- `cad/agriseed_metering_v2.scad` — editable conceptual OpenSCAD metering assembly; dimensions are placeholders.
- `drawings/` — architecture, control flow, ground pattern and wiring diagrams.
- `firmware/spacing_controller.py` — pure-Python reference logic, not flight firmware.
- `simulation/` — synthetic variable-speed simulation and sample output.
- `hardware/` — preliminary system design and bill of materials.
- `tests/` — unit tests and validation protocol.
- `docs/FORM2_working_draft.md` — preliminary Indian patent disclosure draft, not filing-ready.

## Run
Python 3.10+:
```bash
python simulation/run_simulation.py
python -m unittest discover -s tests -v
```

The simulation is synthetic; it does not model seed aerodynamics, rotor downwash, wind, GNSS error or actual ground deposition. Bench-test the metering mechanism before any UAV integration. Measure singulation, skips, doubles, jams, seed damage and deposition coordinates under controlled conditions.

## Engineering and IP cautions
All CAD dimensions are placeholders. Select a crop and measure a representative seed lot before sizing the metering disc, clearances, materials and actuator. The overall concept of UAV seed dispersal and automated release has existing patent literature; novelty and inventive step are not established. Indian Patents Act Sections 3(h) and 3(k), among other requirements, need professional assessment. Do not file the draft without completing the embodiment and consulting an Indian registered patent agent.

Check current DGCA requirements and airspace restrictions before operation. Never test payload release over people, roads, animals, buildings or public spaces.
