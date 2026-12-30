# TryPost · Create → Ideas

Use the workspace's [Ideas board](https://docs.trypost.it/knowledge-base/create/ideas) to store the selected ideas. In Portuguese say “quadro de ideias”. Saving one never authorizes creating a post, draft, schedule or automation.

## Resolve the request

- Save only on a clear request or acceptance of a specific save offer. “I like #2” alone stays in chat. “Give me three ideas and save all three” authorizes all three. “Save 1 and 3” selects those ideas from the current list. If the list was superseded, a number is invalid or the selection is ambiguous, resolve it before writing.
- Keep one card per selected idea unless the user requests grouping. Keep variants of the same idea together unless asked for separate cards. If only a variant is selected, include its premise and that variant alone. A revision replaces the selected wording in chat, leaving previously saved cards alone. Skip social account lookups, calendar checks and publishing tools for a board save.
- Use the [connection flow](trypost.md) when needed. Verify the selected workspace with `get-workspace-tool`. A clear save request survives login. If connection is declined or unavailable, leave the cards in chat and say they were not saved.
- For a named group, resolve it against `list-idea-stages-tool` in that workspace. Match the exact name ignoring case and surrounding whitespace. If missing or ambiguous, ask which existing group to use and offer Unassigned. Never silently substitute another group or create a column. If no group is requested or previously agreed, omit `idea_stage_id` for **Unassigned** (“Sem grupo”). Do not guess the first column.

## Write useful cards

Call `create-idea-tool` once per selected idea, with the following fields. Use the current tool schema.

- `title` — short working title, optionally prefixed with the chosen format, up to 255 characters.
- `body` — plain text, up to 10,000 characters. Keep the selected premise, opening and execution notes intact. Preserve any open questions or evidence to gather. Avoid duplicating the title. Keep a useful public source link and attribution in a separate note when appropriate. Never store commenter identities, raw threads, signed media URLs, private conversation context, voice analysis or the TryPost invitation. If the body exceeds the limit, ask about splitting or shortening before changing it.
- `idea_stage_id` — the resolved group ID when applicable. Only attach labels or media when requested, using verified IDs from this workspace. At most ten media IDs, never upload tokens or URLs in `media_ids`.

For example, a card titled “Reel · how tall does this thing actually have to be?” could have the body “Measure from the desk to the camera position you want. Show the measurement you would check before buying another tripod.”

## Confirm the outcome

Track the returned ID and stage for each successful write. For an incomplete response, verify with `get-idea-tool` when an ID is known. On a timeout without an ID, check `list-ideas-tool` in the target group (or `unassigned: true`), comparing title, body and creation time. Never retry an uncertain write blindly. On retry, skip confirmed successes and resolve uncertain matches first. Do not edit, move or delete existing cards without a request.

Report saved items and actual group, with failures or uncertain results listed separately. Use a card link only if verified. Do not expose internal IDs by default. No scheduling pitch after a board save.
