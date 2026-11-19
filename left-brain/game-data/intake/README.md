# Intake database (buffered data / incomplete updates)
One staging layer for ALL trunk databases instead of forking each one.
Writes land here as `buffered`, get validated, then `drain.py` applies
the ready ones to their target DB. Anything that can't apply stays
visible in `pending_writes` with its error — nothing silently lost.
