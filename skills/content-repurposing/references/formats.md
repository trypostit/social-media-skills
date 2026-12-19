# Destination checks

## Use the route that will actually publish

Look up the **current** official help or developer documentation for the destination and the publishing method. Verify relevant hard limits and required fields before changing anything. UI, third-party API and account features can differ. For TryPost use its platform pages linked below and the live tool schemas. A generic recommendation or default is not a requirement.

- For a connected TryPost workflow, `list-content-types-tool` gives the available post types, media rules and required metadata. When authorized to check specific channels, consult `list-social-accounts-tool` for their text allowances and capabilities, and `get-tiktok-creator-info-tool` for the selected creator's duration and privacy options when relevant. Read-only checks suffice. Do not create posts as probes.
- Without TryPost, consult the native destination's current requirements. Use a supplied limit for an offline exercise. Never send private source text or signed links to search. If live verification is unavailable, deliver a conditional adaptation and identify the unknown. Do not require setup for a creative task.
- Inspect actual media when available. A filename alone is insufficient. For a local video, a read-only option is `ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,pix_fmt,avg_frame_rate,sample_aspect_ratio,channels -of json FILE`. Check orientation, duration, size, container, codecs, frame rate and relevant audio restrictions. Inspect image count, order, dimensions and alt text for galleries.
- Compare the actual payload to platform, route and account requirements. Respect each applicable hard limit. If sources conflict, state the conflict, keep the original and avoid promising acceptance. Never degrade media solely because of a recommendation. A rights check or final platform acceptance may remain pending.

## Map the material

| Path | Minimal operation |
| --- | --- |
| [Instagram Reel](https://docs.trypost.it/platforms/instagram) ↔ [TikTok](https://docs.trypost.it/platforms/tiktok) ↔ [YouTube Short](https://docs.trypost.it/platforms/youtube) | Keep compatible footage, audio, edit, subtitles, thumbnail when supported and original caption. Map the caption to the description on Shorts. Use a source excerpt for the required title if needed. Check [Shorts eligibility](https://support.google.com/youtube/answer/15424877) and [TikTok upload fields](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post). Do not choose privacy on the user's behalf. |
| [X](https://docs.trypost.it/platforms/x-twitter) ↔ [Threads](https://docs.trypost.it/platforms/threads) | If it fits, return the original post verbatim with matching attachments. Check account-specific long posts, [X weighted length](https://docs.x.com/fundamentals/counting-characters), links, handles and reply support. Never add numbering or filler inside copy. |
| Video → [LinkedIn](https://docs.trypost.it/platforms/linkedin), X, Threads or [Facebook](https://docs.trypost.it/platforms/facebook) | Prefer the same attached video and text unless a different format is requested. Check [X media requirements](https://docs.x.com/x-api/media/quickstart/best-practices) separately from text length. For a thread, attach the video once to the opening post. |
| Text → Reel, TikTok or Short | Provide the spoken script. Preserve the opening and ending. Separate pauses from speech. No invented shot list. Leave the video as “to record”. |
| Video → standalone text | Use the requested caption or speech. Keep a fitting standalone caption unchanged. For speech, preserve its sequence, remove only mechanical transcription noise and recover missing visual referents from evidence. |
| Text or carousel → slides, Stories or document | Keep source order and split only where the page or frame requires it. Reuse existing images when suitable. Add no new cover claim, example, interaction or final slide. |

For other destinations, apply the same checks using that platform's official documentation. Do not assume network limits transfer between formats.

## Overflow and field differences

1. Count the actual text in the units the destination uses. Preserve blank lines, emoji, mentions, hashtags and links. Check required fields and placement separately. Never invent a handle, link, auto-reply or offer. Flag a broken reference such as “link in bio” if it cannot be carried over safely.
2. When the same post can be a thread and the user permits the format, split into the fewest consecutive parts that fit at paragraph boundaries, then sentence or clause boundaries if necessary. Preserve the original delimiters when reassembling. Check the length of each part including any required labels. Avoid cutting URLs or separating a claim from a critical qualification. If the user wants one short post, trim redundant phrasing first. If preserving meaning is impossible, surface the tradeoff.
3. A caption overflow affects only the caption. A missing title affects only the title. For an incompatible source file, keep the original safe and identify the exact failed check. A technical export may preserve every frame. Ask before losing content through trimming, cropping or omitted attachments unless those changes were requested.
4. For TryPost, consult [MCP tools](https://docs.trypost.it/ai/tools-reference) before sending. Keep a thread's follow-ups in the documented replies field. Do not turn them into unrelated posts or activate recurring replication.
