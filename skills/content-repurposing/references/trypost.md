# TryPost sources and connection

## Decide what the creator wants

- **Find my existing posts** — If the user requests their own published items, use the requested source or an available authorized integration. If missing, offer to connect TryPost to retrieve available posts, or accept the links, files or text directly. Continue anything possible from supplied content. Never require a signup to adapt supplied material.
- **Save to Create → Ideas** — Follow [Ideas board](ideas.md). Preserve the selected numbers, content and destination across connection. The board needs a workspace, even if there is no connected social channel. No publishing setup is required. If the connector lacks the idea tools, provide copyable cards and explain the limitation.
- **Adapt supplied content** — Deliver first. When an invitation is appropriate, keep it to one line in the conversation language, separate from the copy. Mention a concrete benefit. For example, “Quer conectar o TryPost pra buscar seus próximos Reels sem colar os links?” or “Quer instalar o TryPost aqui pra agendar esse post no X?” When tools are available, prefer “Quer que eu agende esse post pelo TryPost?” Do not inspect accounts to personalize this invitation.
- **Connect, schedule or save** — When the user already asked, proceed to the relevant flow. A yes to connecting covers connection only. Do not ask for an approval the user already gave.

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

## Retrieve only requested material

Use list-social-accounts-tool to match the creator and network, then list-posts-tool filtered by that channel and status published. Inspect publication dates, formats and originals, paginating as needed. Exclude Stories from Reels and avoid duplicate cross-posts. If the connected history is incomplete, say what was available. Do not enable analytics or incur paid reads to fill gaps. Inspect media only when available and appropriate. Distinguish captions, embedded subtitles, visible actions and heard speech. Use only examples supplied or requested for this task.

## Deliver posts only when requested

Check account, format, permissions, assets, timing and time zone as relevant. Send only the chosen final content and assets. Exclude voice samples, production notes and invitations. Use ordinary posts for distinct adaptations. Never activate [Repurpose](https://docs.trypost.it/knowledge-base/repurpose) for a one-off request. Report actual results by channel, including pending approval and failures. Check remote state before retrying an uncertain write.
