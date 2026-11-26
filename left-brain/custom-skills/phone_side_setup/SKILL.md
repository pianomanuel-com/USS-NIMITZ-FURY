# Phone side setup

## Give one tap at a time

- Give the user one tap or one field at a time when a setup needs their hands on their phone.

- Wait for the user to confirm that tap before you give the next tap.

- Say plainly at the start that you cannot tap their screen and that they do the taps while you guide them.

- Keep each reply short enough to read on a phone, with the next tap named first.

## Give config in one copy paste block

- Put every value the user must paste in one short block, with each value on its own line.

- Name the exact field for each value, such as the base URL field or the model field.

- Give the key by name only, such as the key named in the account, and never paste a secret value in chat.

- Ask the user what the screen says after they save, instead of repeating the whole config.

## Pause cleanly on Hold and Stop

- Stop giving steps at once when the user says Hold on or asks to pause.

- Send no timed nudge after a Hold, and do not warn that you will let them go soon.

- Leave the setup exactly where it is when the user says it is too hard or that they cannot do it now, and say nothing was lost.

- Answer a Stop with one word and silence, with no follow-on question and no new step.

- Treat a new order after a Stop as a fresh scope, and carry nothing pending across the Stop boundary.

## Check before you repeat

- Ask what the user sees on the screen before you repeat a step they already tried.

- Give a different route only after the user reports what the first route showed.

- Offer to pick up the setup later when the user wants to stop, and hold the saved config until they return.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a short voice message file with the next tap when reading is hard for the user.

- Offer to write the saved config to a file the user can open later, instead of repeating it in chat.

- Ask the user to take a photo of the screen when words alone do not settle what they see.
