# Recovery plan worksheet (Project 2)

## Recovery targets

| Critical process | Max tolerable downtime (hours) | Recovery time target (hours) | Recovery point target (hours) | Systems needed | Data, identities, and vendors needed |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Backup scope

| Item | Backed up? | Protected copy (offline or immutable)? | Separate credentials? | Last restore test |
| --- | --- | --- | --- | --- |
| Critical data |  |  |  |  |
| Critical systems |  |  |  |  |
| Identity services |  |  |  |  |
| Virtualization management |  |  |  |  |
| SaaS data |  |  |  |  |

## Restore test plan

1. Pick the critical process and the systems the process needs.
2. Restore to an isolated location.
3. Start the clock when the incident declaration is made. Stop the clock when the process runs.
4. Record the measured time against the target.
5. Log gaps and owners. Schedule the next test inside 180 days.

Record results in the [restore test log](../../templates/restore-test-log.csv).
