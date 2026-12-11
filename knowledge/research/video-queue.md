# Video queue (videos waiting for a local `youtube-watch` read)

The weekly cloud job cannot reach YouTube. It appends credible new videos here (and lists them in its report under
"Needs local check"); a session on the user's PC processes them per MAINTENANCE.md "Local video follow-up".
Skip a video that already has `research/videos/<video id>.md`. Append only; change only the last column.

Columns: url | channel | date published | why it is worth reading (what it may add or correct) | state
State: `open` · `done YYYY-MM-DD` (notes in `research/videos/<id>.md`) · `skip <reason>`

| url | channel | date | why | state |
|---|---|---|---|---|
