# Rider regression checklist

Use three separate disposable test copies, one per loader. Keep the working installation untouched.
Record game revision, loader commit, plugin SHA-256 and fresh settings for each row.

| Loader | Driver | Passenger | Seat and vehicle changes | Reload |
| --- | --- | --- | --- | --- |
| Official VODKA | pending | pending | pending | pending |
| Hodenbaer All-PR | pending | pending | pending | pending |
| PascalVODKA | pending | pending | pending | pending |

In offline gameplay, repeat the same route three times per combination of No Vehicle Ejection and No Ragdoll on/off.
Use a motorcycle and bicycle where seats exist. Compare level and inverted landings with the disabled baseline.
Record ejections, unexpected task resets and stuck controls separately. Verify manual exit, seat swap, car entry,
character change and remount. Restart and verify persisted settings. Record unavailable seats as unsupported.
Stop on crash, keep sanitized logs, and restore the disposable copy. Simulator assertions cannot establish physics results.
