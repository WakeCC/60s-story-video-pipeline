# Fixed camera video series

## Lock the look before generating

- Create one reference still for each main character before you generate any segment.

- Crop any text out of a reference still before you feed it to the generator.

- Keep costume, face, hair and props identical in every prompt for the same character unless the user orders a change and you have locked a new still and a new prompt block for that change.

- Write the camera position, framing and left to right layout in fixed coordinates in every prompt.

- Refuse closeups, reverse angles, pans, tilts and zooms unless the user asks for one in words.

## Lock a character pack before you generate a character

- Save each supplied reference image unchanged before you generate, and keep cropped front, side, back, face, hand, foot, and top views beside it when they exist.

- List every visible feature of the reference as a separate checklist item before you generate, including eye shape, head share, body share, and any feature the reference shows as absent.

- Write one locked prompt block from the reference and reuse it word for word in every prompt for that character.

- Follow the locked prompt block over any later wording from a draft or from the generator, and use the locked wording instead of the later wording.

- Accept a user ordered change that contradicts the locked prompt block, and make a new locked still for the change and write a new locked prompt block from that still before you generate, and use the new block for later work on that change.

- Edit the reference image when you need a new pose or a still or a GIF, and change only the pose while you keep the face unchanged.

- Never generate the character from text alone when a reference image exists.

- Never report the character as matching until every checklist item has been checked against the reference.

- Name any checklist item that failed instead of giving a general pass, and redo the check before you deliver when a check has not been run.

## Generate the first segment as the camera template

- Generate segment one first and watch the full result before you continue.

- Save the final frame of segment one as the camera template for the series.

- Keep the old version of a segment when you redo it so the user can compare the two.

- Name each delivered file with the series, the scene and the segment number.

## Continue later segments from the template

- Feed the segment one frame as the visual base for segments two and three.

- Repeat the same camera coordinates and the same layout in each later prompt.

- Change only the action and the dialogue in a later segment and keep everything else fixed.

- Generate one segment at a time and check it before you start the next one.

## Check each segment before delivery

- Watch each segment end to end and compare its framing with segment one.

- Check face, costume and props against the reference still for every character on screen.

- Report any drift you see in plain words and name the segment that needs a redo.

- Redo only the segment that drifted and leave the good segments untouched.

- Deliver the final length in seconds and name any segment that is shorter than planned.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to name one segment to redo when several segments drift.

- Offer a still image check of the camera template before you generate the moving segments.

- Split a long scene into shorter segments when one segment keeps drifting.
