# Verify an audio inventory

## Establish the baseline

Read the release manifest, master, alternates, stems and existing analysis pins. Probe stream layout, sample rate and decoded sample count. Hash each physical source and compare the expected artist, edition and track order.

## Procedure

Group byte matches separately from alternate encodes. Test decode to the end. Compare offsets, silence and channel mapping before reusing cues. A matching duration cannot establish source identity.

## Verify and record

Return a table of verified masters, unresolved matches and stale derivatives. Keep original bytes and rerun dependent analysis only for changed sources.

## Distinguish decoder support from actual file integrity

A standard-library WAV-header reader may reject IEEE floating-point PCM (`format 3`) on an otherwise readable file. Before assigning corruption, inspect the exact file using a qualified FFprobe (`-show_streams -show_format -of json`), then perform a full FFmpeg decode (`-v error -i <file> -f null -`) and retain stderr, exit status, sample rate, channels, codec, duration and file hash. Do not convert or overwrite the original just to satisfy a metadata reader. An unavailable channel layout stays unknown; full decode proves technical readability, not listening or canonical-master authority.
