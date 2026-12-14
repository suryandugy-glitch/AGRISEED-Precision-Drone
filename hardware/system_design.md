# System design and build sequence

## Design inputs
- Crop and measured seed lot dimensions.
- Agronomic row and in-row spacing; single seed or cluster.
- UAV payload mass and centre-of-gravity limits.
- Operating speed, altitude, battery reserve and abort criteria.

## Mechanical chain
Hopper -> throat -> agitation element -> metering disc -> discharge window -> optical passage sensor -> delivery chute. Keep the disc removable for cleaning and inspection.

## Prototype phases
1. Transparent hand-driven bench fixture.
2. Motorised bench fixture with current logging.
3. Sensor integration and false-trigger testing.
4. Payload-only static-frame test.
5. Controlled ground-motion test for distance triggering.
6. Flight testing only after structural, electrical, regulatory and safety review.

## Failure response
| Failure | Detection | Safe response |
|---|---|---|
| Hopper bridge / empty pocket | No passage after index | Stop dispensing and alert |
| Double feed | Sensor pattern / downstream count | Stop and recalibrate |
| Actuator stall | Encoder timeout / overcurrent | Disable motor and latch fault |
| GNSS degradation | Navigation-valid flag | Disable dispensing |
| Turn / outside boundary | Mission state | Disable dispensing |
| Low battery | Flight-controller reserve flag | Stop planting and return safely |
