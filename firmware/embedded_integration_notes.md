# Embedded integration notes

The Python controller is reference logic, not deployable flight firmware. Keep the aircraft flight controller independent and authoritative for stabilisation, failsafe and return-to-home.

Suggested payload interface signals:
- `DISTANCE_DELTA`: valid along-track distance increment.
- `TRACK_ENABLE`: active planting segment.
- `NAV_VALID`, `ATTITUDE_VALID`, `BATTERY_OK`: safety gates.
- `ACTUATOR_HOME`: index/reference confirmation.
- `SEED_PASS`: optical sensor event.
- `FAULT`: payload fault indication.

Use a regulated actuator rail sized for stall current, separate motor return from sensor ground with a planned star point, fuse/current-limit the actuator, suppress transients and provide a hardware pull-down that disables the driver when MCU pins float. Confirm exact voltage levels and flight-controller pinout from manufacturer documentation before wiring.
