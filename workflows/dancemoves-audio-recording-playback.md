# Drive a page from recorded motion

## Establish the baseline

Verify the selected audio, timing origin, recording rate, rig mapping and finite bounds. Keep source seconds as the only transport clock.

## Procedure

Map each audio position into the recorded interval. Handle pause, seek, replay, rate change and end explicitly. Interpolate continuous tracks and step discrete state. Limit updates to the active interval.

## Verify and record

Compare known poses after direct seeks and normal playback. Check reduced motion, background return, late load and repeated initialisation.
