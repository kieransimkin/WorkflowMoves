# Diagnose slow local work

## Establish the baseline

Identify the owned process, children, working directory and progress file. Sample CPU, memory pressure, free space, disk queue, read and write throughput twice with timestamps.

## Procedure

Compare changes in output size and progress counters. A waiting thread may be blocked on storage. Distinguish a full disk, paging, contention and an inaccessible output location.

## Verify and record

Reduce competing work within scope. Never terminate unrelated helpers. Document observations before declaring a deadlock or repeating a job.
