# Mix background music for a narrated video

## Map the music to the story beats

- Split the narration into its story beats before you choose or generate any music, and name what changes at each beat.

- Give each beat its own musical job, such as low and quiet for a still opening, the heaviest hit at the turning point, wide and solemn after the turn, and warm for the close.

- Generate or select music per beat when one mood bed would flatten the story, and crossfade at the beat boundaries instead of cutting hard.

- Write the intended intensity arc down before mixing, ranking the beats from quietest to loudest, so the mix can be checked against it.

## Set levels by measurement, not by feel

- Measure the music level in the narration pauses with an audio level tool, and report that pause level for each segment.

- Start near a pause level of about minus 30 dBFS mean when the narration peaks near minus 5 dBFS, then adjust from what you hear. A pause level near minus 40 dBFS or lower has proved inaudible on a phone speaker in practice, so do not deliver it as a finished mix.

- Duck the music under the narration with sidechain compression or manual gain, and keep the ducking shallow enough that the music stays present between phrases.

- Put a limiter on the final mix and keep the true peak below minus 1 dBFS.

- Normalize each generated segment by gain to the intended intensity arc. Do not trust words like quiet or grand in a generation prompt to produce that arc, because generators follow them poorly.

## Check the whole mix before delivery

- Listen to the full mixed video from start to finish before delivery, and check that each beat sounds like its musical job and that the loudness arc matches the ranking you wrote down.

- Fix a segment that is too quiet, too loud or wrong in mood by adjusting its gain or regenerating that segment, and listen again before delivering.

- Say plainly in the delivery report when you could not listen to the full mix, and give the measured pause level for each segment either way.

- Treat a user report that the music is too quiet or does not fit as a mix defect to correct in one pass, by re-measuring the pause levels and re-checking the beat map, rather than nudging the volume a little at a time.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a short preview of the loudest and quietest beats before rendering the full video when the user has already corrected the music once.

- Keep the narration, music and effects as separate stems so a level or mood fix does not require regenerating the whole video.
