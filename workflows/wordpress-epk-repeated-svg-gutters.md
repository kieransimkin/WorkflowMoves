# Diagnose repeated SVG gutters

## Establish the baseline

Measure the viewport, wrapper, viewBox, tile size and painted bounds across breakpoints. Record which edges show blank columns.

## Procedure

Compare intrinsic aspect, preserveAspectRatio, background position and fractional tile spacing. Correct the owning layer and test at adjacent widths and device pixel ratios.

## Verify and record

Check horizontal overflow, tall-page scrolling, zoom and content clearance. Recheck the signed-out page after deployment.
