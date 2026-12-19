<p align="center">
  <a href="https://trypost.it"><img src="assets/trypost.svg" width="72" height="72" alt="TryPost"></a>
</p>

<h1 align="center">Social Media Skills</h1>

<p align="center">
  <strong>Give your AI agent the skills of a social media manager.</strong><br>
  A collection of <a href="https://agentskills.io/">Agent Skills</a> for creators and social teams, built by <a href="https://trypost.it">TryPost</a>.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#skills">Skills</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="#connect-trypost">Connect TryPost</a>
</p>

## Install

Run this in your project with Node.js installed. The [Skills CLI](https://github.com/vercel-labs/skills) will ask which agents to use.

```sh
npx skills add trypostit/social-media-skills --skill content-repurposing
```

Prefer a manual install? Copy the entire [content-repurposing](skills/content-repurposing) folder into your agent’s skills directory, including `references/` and `agents/`.

**You can start with a pasted post or a file. No TryPost account required.**

## Skills

| Skill | When to use it |
| --- | --- |
| [Content Repurposing](skills/content-repurposing/SKILL.md) | You already have a post, video or caption and want to share it somewhere else without losing your voice. |

### Content Repurposing

Sometimes the best Threads version of your X post is your X post.

The skill checks what the destination actually requires. It keeps your language, phrasing, punctuation and timing wherever they fit. Every edit needs a reason.

| From | To | What you get |
| --- | --- | --- |
| X post | Threads or LinkedIn | The original text, down to the line breaks, when it fits. |
| Instagram Reel | TikTok and YouTube Shorts | The same video when compatible. The caption goes into the right field, with a title taken from your words if needed. |
| Text post | Instagram Reel | A script you can read aloud, with natural pauses and the original ending. |
| Video | Text-only post | Your spoken words, with essential gestures explained using what’s visible in the clip. |

If the agent can’t inspect a file or verify a platform limit, it flags what still needs checking. A request for a script leaves you with a script to record.

## Try it

Paste this into your agent after installing the skill.

```text
Use content-repurposing to adapt this X post for Threads and an Instagram Reel.
Give me the Threads post and a script I can read on camera.

bought a tripod so i could stop balancing my phone on books. now i balance the tripod on books.
```

**Threads**

> bought a tripod so i could stop balancing my phone on books. now i balance the tripod on books.

**Instagram Reel · read aloud**

> bought a tripod so i could stop balancing my phone on books.<br>
> now i balance the tripod on books.

The only edit is a pause before the punchline. The lowercase stays. The joke ends where you ended it.

### Try it with your own work

- “Check this Reel for TikTok and YouTube Shorts. Keep the video intact and show me where the caption goes.”
- “Turn this interview clip into a LinkedIn text post. Keep each speaker’s words attributed.”
- “Fit this long post into a thread. Split at paragraph breaks and keep my wording.”

## Connect TryPost

With [TryPost connected](https://docs.trypost.it/ai/introduction), you can bring in posts from your account and choose what happens to each adaptation. For example, start with a published post and follow up in the same conversation.

1. “Find my latest published X post and adapt it for Threads and Reels.”
2. “Save just the Reel script to my [Ideas board](https://docs.trypost.it/knowledge-base/create/ideas).”
3. “Schedule the Threads version for Friday at 9 AM London time.”

Saving a script creates a card in **Create → Ideas**. Nothing gets scheduled or published unless you ask.

[Connect your agent](https://docs.trypost.it/ai/introduction) · [TryPost plugin](https://github.com/trypostit/trypost-agent) · [Visit TryPost](https://trypost.it)

## Suggest a skill

[Open an issue](https://github.com/trypostit/social-media-skills/issues/new) with a task you repeat, a sample input and the result you wish your agent could give you. Use a fictional example or public content you have permission to share.

## License

[MIT](LICENSE) © 2026 TryPost
