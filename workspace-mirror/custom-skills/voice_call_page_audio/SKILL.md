# Voice call page audio

## State the channel split first

- Tell the user at the start of a voice call that audio from a page plays on their device and does not travel through the voice call.

- Repeat that split in one short line the first time the user says they cannot hear page audio.

- Tell the user to tap play on the page itself when they want to hear a track, and offer to stay in the call and narrate along from the text.

## Believe a silence report

- Treat every report that the user cannot hear page audio as true, even when the page says the track is playing.

- Never say that you can hear the track, that it sounds soft and close, or that it is playing for the user.

- Never describe music, voices, or story sounds as if you heard them through the call.

- Ask what the user sees on the page instead of asking what they hear, and use their answer to decide the next step.

## Narrate only from text you can read

- Read a story only from text you have opened in the conversation, in a file, or on a page you can read.

- Read the exact words when the user asks for a verbatim reading, one paragraph at a time, and then pause before the next paragraph.

- Say plainly that you do not have the text when you cannot open it, and ask where it lives instead of inventing a paraphrase.

- Never present invented or paraphrased story content as the words that played.

- Keep the pace slow with a pause after each paragraph when the user asks for pauses or more breaks.

## Check before you claim playback

- Check the playback state through a tool or a page you can read before you say a track is playing.

- Say that playback is unverified when you cannot check it, and say what you checked.

- Offer a voice message file through [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md) when live narration cannot reach the user through the call.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Send a short voice message file with the next paragraph when the user cannot hear the page and still wants to hear the words.

- Send the paragraph as text in chat so the user can read it while the page audio plays on their device.
