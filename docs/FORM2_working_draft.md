# FORM 2 — COMPLETE SPECIFICATION (WORKING INVENTION-DISCLOSURE DRAFT)

**THE PATENTS ACT, 1970 (39 of 1970)**

## Title
A UAV-MOUNTABLE SEED-METERING ASSEMBLY WITH REPLACEABLE SEED-ENGAGING MEMBER AND PASSAGE-VERIFICATION INTERFACE

## Applicant and inventor
[Confirm legal applicant name/address, actual inventors, ownership and institutional permissions before filing.]

## Field
The disclosure relates to agricultural engineering payloads for unmanned aerial vehicles, particularly seed-metering assemblies with replaceable seed-engaging members, actuated discharge and passage verification.

## Background
UAV seed/seed-ball distribution, automated hopper release, navigation-coordinated sowing and predetermined spacing are already described in patent literature. Search leads previously identified for further verification include IN201911036837A, IN202011050248A, IN202241004504A, IN202421067464A and WO2025229677A1. This is not a complete or verified prior-art search; full documents, claims, priority dates, families, prosecution histories and legal status must be checked.

Irregular seed geometry, variable hopper head pressure, bridging, vibration and indexing errors may cause a metering cycle to produce zero, one or multiple seeds. A controller command alone does not prove a seed passed through the discharge path.

## Object and summary
A proposed assembly comprises a seed reservoir with feed throat; a replaceable metering member having seed-receiving formations; an actuator that indexes the member between loading and discharge regions; a delivery passage; and a detector that senses a seed crossing a sensing zone. A payload controller may associate a passage event with an actuator cycle and inhibit subsequent actuation if passage is not detected within a configured interval.

In an optional UAV integration, a mission interface supplies track state and valid travelled-distance information. Dispensing may be inhibited during turns, outside a defined field boundary, or when navigation or payload fault conditions occur. These are proposed engineering goals, not proven novelty.

## Detailed description
The UAV carries the assembly on a mounting frame designed around approved payload and centre-of-gravity limits. A removable reservoir feeds seeds through a throat to a replaceable rotary metering disc. Circumferential formations are sized from measured seed dimensions, not an assumed nominal size. A housing constrains seeds outside the discharge region. An optional low-speed agitator may reduce bridging, subject to seed-damage testing.

An actuator indexes the disc. An actuator-position indication may confirm indexing. A detector, such as an optical interrupter, detects a seed crossing a sensing zone in the delivery passage. This confirms passage through that zone only; it does not establish final ground placement.

A payload controller may receive valid travelled-distance increments and active-track enable information. It may accumulate distance and request a metering cycle at a selected spacing interval. It may inhibit dispensing during turns or invalid navigation states. The flight controller retains authority over aircraft stabilisation, failsafe and return-to-home.

Bench tests should record misses, multiple feeds, jams, sensor errors, seed damage, actuator current and temperature. Ground trials should measure actual deposition coordinates. No numerical performance result is asserted.

## Preliminary claims — not for filing
1. A seed-dispensing assembly comprising a seed reservoir defining a feed throat; a replaceable seed-metering member having a plurality of seed-receiving formations; an actuator coupled to index the member between loading and discharge regions; a delivery passage; and a passage detector positioned to detect a seed crossing a sensing zone.
2. The assembly of claim 1, wherein the replaceable member is selected from a set having different formation dimensions corresponding to measured seed-size ranges.
3. The assembly of claim 1, further comprising an agitator adjacent to the feed throat.
4. The assembly of claim 1, further comprising an actuator-position sensor, wherein a controller associates an index indication with a passage-detector event.
5. The assembly of claim 4, wherein the controller inhibits subsequent actuation when the passage event is absent within a predetermined interval.
6. The assembly of claim 1, wherein the metering member is a rotary disc with formations distributed around a rotational axis.

**Claim-risk note:** Rotary seed plates, metering systems, optical passage sensing, UAV payloads and distance-based sowing may each have prior art. A claim chart and a clearly identified novel technical relationship or geometry are essential.

## Abstract
A proposed UAV-mountable seed-dispensing assembly includes a seed reservoir, replaceable metering member, actuator, delivery passage and detector that senses a seed crossing a sensing zone. A controller may associate the detector event with an actuator cycle and inhibit a subsequent cycle when passage is not detected within a predetermined interval. In a UAV implementation, dispensing may depend on active-track state and valid travelled-distance information.

## Indian filing caution
This is not a filing-ready specification or legal opinion. Indian patentability requires novelty, inventive step and industrial applicability. Section 3(h) excludes a method of agriculture or horticulture; Section 3(k) excludes computer programs per se and algorithms. A concrete apparatus claim still requires full examination against exclusions and prior art. Consult a registered Indian patent agent before filing, and avoid public disclosure until filing strategy is settled.
