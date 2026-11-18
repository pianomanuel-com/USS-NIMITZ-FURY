# ACTIVATION — online mirror checklist for Robert

Owner: Joseph Robert Manuel, IV. This is the exact, complete list of what
Robert must do to activate the online mirror. Nothing here happens on its
own. Eve (CEO) will not spend money or provision anything without Robert
completing these steps in order.

**Jargon guide:** *Azure* = Microsoft's cloud service (rented computers you
use over the internet). A *subscription* = your Azure billing account — the
thing that lets Azure charge you. A *VM* (virtual machine) = one rented
computer in Azure's data center. *SSH* = the secure way we log in to that
rented computer.

## The checklist

### Step 1 — Sign up for Azure and get your subscription ID

1. Go to the Azure sign-up page (azure.microsoft.com) and create your
   account. Use whatever email and payment method you want — this is your
   account, in your name.
2. Complete the sign-up, including the payment method. Microsoft may place
   a small temporary hold to verify the card; that is normal.
3. After sign-up, open the Azure portal (portal.azure.com), go to
   **Subscriptions**, and copy your **Subscription ID** — it looks like a
   long code with dashes, e.g. `12345678-abcd-1234-abcd-1234567890ab`.
   Keep this private; it is the key to your billing account. (You will
   paste it into a command in Step 3 — it is never written to a file by
   our scripts.)

### Step 2 — Decide the budget and the SSH allow-list

4. Decide your monthly budget for the mirror. The spec
   (`mirror-spec.md`) targets one small VM (Standard_B2s) — a small
   single-digit monthly figure at list prices — but **you approve the
   actual number** before anything is spent.
5. Write down the internet address(es) you will connect from (your home
   IP — search "what is my ip" if you are unsure). Only those addresses
   will be allowed to log in to the mirror. This is the SSH allow-list.

### Step 3 — Record your intent (two commands)

6. In your terminal, tell the staging scripts about your subscription:
   `export AZ_SUBSCRIPTION="<paste your Subscription ID here>"`
   (This only sets a value in your current terminal session. Our scripts
   redact it in every file they write — the full value is never saved to
   disk by us.)
7. Record your intent to allow provisioning:
   `export AZURE_ALLOW_PROVISION=1`
   Nothing happens yet. This just records that *you* said yes.

### Step 4 — Stage the plan (dry, reversible)

8. Run: `./deploy-mirror.sh --confirm`
   - The script checks all three gates (subscription set, intent
     recorded, `--confirm` passed). If any is missing it **refuses loudly**
     and writes nothing.
   - With all gates passing, it writes a dated plan file under
     `./plans/` — **local disk only, no cloud calls, no spend**. This is
     the exact plan a later step would execute.
9. Read the plan file. Check the VM size, region, roles, and cost against
   your budget decision from Step 2. Tell Eve if anything should change.

### Step 5 — Verify, then authorize the real build

10. Run the test suite: `./tests/test-mirror.sh` — it proves the gates
    hold, staging is spend-free, and every script is idempotent.
11. Review `./plans/mirror-plan-<date>.md` one more time.
12. **Only when you are satisfied**, say so explicitly — the actual Azure
    build (resource group, VM, disk, network) happens in a separate,
    Robert-signed step after this staging package. Nothing in this
    package builds it on its own.

## Verification steps (after the real build, later)

- [ ] The VM appears in your Azure portal under resource group
      `manuelops-mirror`, East US.
- [ ] You can SSH in with your key (key-only, non-default port), and only
      from your allow-listed IP(s).
- [ ] `sudo ufw status` shows default-deny inbound with SSH allowed;
      `sshd -T` reflects the hardened config.
- [ ] Unattended security upgrades are enabled.
- [ ] A test encrypted backup round-trips (push `.enc`, verify manifest
      hash, pull back, decrypt locally, compare) before any real data
      moves.
- [ ] The site role serves the private app on the private endpoint only —
      no public DNS entry exists.

## If anything looks wrong

Stop. Do not pass `--confirm` again. Tell Eve what you saw. The staging
is fully reversible (delete `./plans/`), and until the real build step,
nothing exists in Azure to clean up.
