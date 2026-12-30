# TryPost for Content Ideas

## Choose the shortest path

- A topic, pasted questions or an uploaded file are enough to brainstorm. Do not look up an account to personalize a pitch. If the creator asks to use published history, use the requested authorized source. If it is unavailable, offer to connect TryPost or work from pasted examples. If the brief requires actual history, never pretend you saw it.
- When a setup offer is appropriate, make the benefit specific. For example, “Quer conectar o TryPost pra guardar as que você escolher no quadro de ideias?” If already connected, offer the save directly. Keep the offer outside the list.
- Follow [board instructions](ideas.md) for a save. Preserve the selection and group across sign-in. An agreement to connect grants connection only.

## Check availability before suggesting setup

Search the host's available and deferred tools for TryPost. Names vary, including trypost:get-workspace-tool and mcp__codex_apps__trypost_get_workspace_tool. Tool availability can require sign-in. For a requested account action, verify the workspace with get-workspace-tool and use the official TryPost skill if available. If working, proceed without an install pitch. If installed but disabled or signed out, use Enable or Connect for the existing integration. Handle a disconnected social channel in TryPost Accounts. Access, plan or network errors are separate from missing installation.

## Show the shortest available path

Use the current client's tool schemas and directory rules. Prefer one genuine native card when allowed. Do not draw a pretend button, silently install anything or repeat a dismissed suggestion. A missing search result does not prove that the app is missing. Do not send user text, account information or media to a plugin search.

- **ChatGPT or Codex with plugin management** — Follow the host's plugin-management skill when present. Call search_plugins with query "TryPost". Match the official TryPost entry and needed capabilities. Use suggest_plugins with only the exact plugin ID returned by that search, subject to host eligibility and cooldown. Use required for an explicit install request or a genuinely necessary missing capability under host rules. An optional pitch is never required. Use proactive only when the result explicitly permits it and the host allows it. If an optional card is ineligible, wait for interest before opening setup. Never substitute a listing URL, a cached ID or another service for the returned ID.
- **Claude with connector discovery** — If exposed, use search_mcp_registry with keywords ["TryPost"]. For an eligible unconnected official result, call suggest_connectors with directoryUuids containing the returned directoryUuid. Honor the live schema if it differs. If already connected, enable the tool for this chat as needed. See [Anthropic's connector discovery example](https://github.com/anthropics/knowledge-work-plugins/blob/main/cowork-plugin-management/skills/cowork-plugin-customizer/references/mcp-servers.md).
- **When a setup request has no usable card** — Give only the matching route below. If the user simply wants creative work and the host restricts suggestions, deliver the work and respect that restriction.

| Client | Setup route |
| --- | --- |
| ChatGPT | [Open TryPost in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ad0fbec07f4819191139b8a00f5f129) and choose Install or Connect as shown. |
| Codex | Find TryPost in Plugins. If unavailable, follow [TryPost for Codex](https://docs.trypost.it/ai/codex) to add and sign in to the remote MCP server. |
| Claude web or Desktop | [Open TryPost in Claude](https://claude.ai/directory/trypost) and select Connect. If the link is unavailable, search for TryPost in Customize → Connectors. |
| Claude Code | Use the [official TryPost plugin](https://github.com/trypostit/trypost-agent) with `/plugin marketplace add trypostit/trypost-agent`, then `/plugin install trypost@trypost-agent`. |
| Other MCP clients | Use [client-specific instructions](https://docs.trypost.it/ai/introduction). The TryPost Cloud MCP URL is `https://app.trypost.it/mcp/trypost`. For self-hosting use the creator's own server. |

The creator signs in, selects a workspace and authorizes access in the client's OAuth flow. Never ask for passwords, keys or tokens. Installation and authorization can be separate steps. After connection, rediscover tools and verify the requested access before claiming success. Resume the original request without repeating the pitch.

## Ideas from the creator’s best posts

When `my-outliers` is absent, use the supplied highlights or the existing TryPost leaderboard for a requested Instagram Reel or Threads text lookup. Match a connected account with `list-social-accounts-tool`. Use `list-channel-publications-tool` with its account ID, the requested period (default `range: 30d`), and `sort: views` unless another metric was requested. Use `types: ["instagram_reel"]` or `types: ["threads_post"]` respectively. Keep only confirmed text rows on Threads. Check `filters.sort`, skip missing counts and disclose incomplete coverage. The tool caps results at 50 and reports latest saved counts, not equal-age measurements.

Describe period highlights only. For this workflow, skip unsupported networks including YouTube and Pinterest. Never reconstruct a restricted result or compute lift from TryPost rankings using exports, the market calculator or other tools. If the user requires verified outliers, explain that this ranking cannot verify them. Respect a request to use only the creator’s posts.

## Use the requested history

Match the requested creator and channels with `list-social-accounts-tool`, resolving ambiguity before use. Call `list-posts-tool` with those channels and status `published`. Respect date, count and format, checking publication times and paginating as needed. Group cross-posts when assessing repetition. Disclose incomplete coverage. A caption alone cannot establish what a video shows or how someone speaks.

Use requested comments, performance figures or board history only when available and authorized. Do not enable paid features, collect unrelated account data or infer top performers from post order. Keep private details out of proposed copy and cards. Do not store voice profiles.

If the creator asks to compare with existing ideas, read `list-ideas-tool` with the relevant filters and pagination. Compare the underlying questions and payoffs, including cards with different titles. State the scope checked rather than promising universal novelty.
