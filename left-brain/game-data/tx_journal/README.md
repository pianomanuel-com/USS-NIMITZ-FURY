# Transaction journal (incomplete transactions, up and down the stack)
Every multi-step operation journals here: layer (ui/api/service/db/worker/external),
operation, and state. `reconcile.py` lists anything still open/incomplete;
`reconcile.py resolve <id> <committed|rolled_back>` closes one out.
