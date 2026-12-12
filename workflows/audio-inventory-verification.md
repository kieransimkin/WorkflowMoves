# Verify an audio inventory

## Establish the baseline

Read the release manifest, master, alternates, stems and existing analysis pins. Probe stream layout, sample rate and decoded sample count. Hash each physical source and compare the expected artist, edition and track order.

## Procedure

Group byte matches separately from alternate encodes. Test decode to the end. Compare offsets, silence and channel mapping before reusing cues. A matching duration cannot establish source identity.

## Verify and record

Return a table of verified masters, unresolved matches and stale derivatives. Keep original bytes and rerun dependent analysis only for changed sources.
