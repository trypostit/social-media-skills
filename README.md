<p align="center">
  <a href="https://trypost.it"><img src="assets/trypost.svg" width="72" height="72" alt="TryPost"></a>
</p>

<h1 align="center">Social Media Skills</h1>

<p align="center">
  <strong>Find your next idea, write in your voice and adapt a post for another platform.</strong><br>
  A collection of <a href="https://agentskills.io/">Agent Skills</a> for creators and social teams, built by <a href="https://trypost.it">TryPost</a>.
</p>

<p align="center">
  <a href="#skills">Skills</a> ·
  <a href="#install">Install</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="#connect-trypost">Connect TryPost</a>
</p>

## Skills

| Skill | Start with | Get |
| --- | --- | --- |
| [Voice Analyzer](skills/voice-analyzer/SKILL.md) **New** | Your posts, captions or transcripts | A private `VOICE.md` with examples of how you write, speak and build an argument. |
| [Content Ideas](skills/content-ideas/SKILL.md) **New** | A topic, a post or an audience question | Distinct ideas for what to post next, with opening lines and details you can show. |
| [Content Repurposing](skills/content-repurposing/SKILL.md) | A finished post or video and a destination | The same message adapted only where the new format requires it. |

Each skill works on its own. Paste your material or attach a file to get started. A TryPost account is optional.

## Install

With Node.js installed, run the command for the skill you want in your project. The [Skills CLI](https://github.com/vercel-labs/skills) lets you choose your agent.

**Voice Analyzer**

```sh
npx skills add trypostit/social-media-skills --skill voice-analyzer
```

**Content Ideas**

```sh
npx skills add trypostit/social-media-skills --skill content-ideas
```

**Content Repurposing**

```sh
npx skills add trypostit/social-media-skills --skill content-repurposing
```

For a manual install, copy the complete folder for your chosen [skill](skills) into your agent’s skills directory. Include its references, agent settings and any scripts.

## Try it

### Voice Analyzer

```text
Use voice-analyzer on these five posts and two Reel transcripts.
Show me how I explain an idea in writing and on camera.
Draft a private VOICE.md I can edit. Flag anything you’re unsure about.
```

The guide shows how you phrase things, address your audience and develop an idea. Include audio or a transcript to analyze speech. Captions provide evidence of writing style.

Ask for a separate `VOICE-REFERENCE.md` to keep examples and corrections. To test the guide, set aside a post and ask the agent to draft from its facts. Compare the draft with the original and point out the first sentence you would change.

### Content Ideas

```text
Use content-ideas to suggest two new Reels for people who film alone.
I have ten minutes at my desk. Here's my last post on X.

bought a tripod so i could stop balancing my phone on books. now i balance the tripod on books.
```

1. **“how tall does this thing actually have to be?”** Measure the gap between the desk and your ideal camera position. Show viewers the number to check before buying a tripod.
2. **“where do i look when i’m looking at myself?”** Record the same line looking at the preview and then at the lens. Play both takes back to back.

Ask for [variations](skills/content-ideas/references/variations.md) to explore three openings or ways to film one idea. For [market research](skills/content-ideas/references/market.md), the agent can look for relevant posts that outperformed a creator’s usual results and questions in the comments. This depends on access to comparable data and public comments. You can also supply anonymized examples or an export.

### Content Repurposing

Sometimes the best Threads version of your X post is your X post.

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

[See other conversions](skills/content-repurposing/references/formats.md), including how to keep a compatible Reel intact for TikTok or YouTube Shorts.

### Use the skills together

Attach your reviewed `VOICE.md` to a new conversation or keep it in the project your agent can read.

> Use Content Ideas to suggest three posts based on my customers’ questions. Use my voice guide for the openings. Once I’ve written one, use Content Repurposing to turn it into a Reel script.

### Try it with your own work

- “Compare my last five posts with recent YouTube videos in my niche. Find questions in the comments that I could answer with a demo. Show me the sources.”
- “Keep the premise of idea 2. Give me two opening lines and a way to show it without filming my face.”
- “These are the questions people ask before their first class. Give me three post ideas, each answering a different concern.”
- “Check this Reel for TikTok and YouTube Shorts. Keep the video intact and show me where the caption goes.”
- “Turn this interview clip into a LinkedIn text post. Keep each speaker’s words attributed.”
- “Fit this long post into a thread. Split at paragraph breaks and keep my wording.”

## Connect TryPost

[Connect TryPost](https://docs.trypost.it/ai/introduction) to work with your published posts. Try “Use Voice Analyzer on my last ten posts on X” or “Use Content Ideas to suggest follow-ups to my last three Reels.”

You can also take an existing post through the following steps in one conversation.

1. “Find my latest published X post and adapt it for Threads and Reels.”
2. “Save just the Reel script to my [Ideas board](https://docs.trypost.it/knowledge-base/create/ideas).”
3. “Schedule the Threads version for Friday at 9 AM London time.”

After brainstorming, you can also say “Save the second idea to my Ideas board.” Each selection gets its own card in **Create → Ideas**. Nothing gets scheduled or published unless you ask.

[Connect your agent](https://docs.trypost.it/ai/introduction) · [TryPost plugin](https://github.com/trypostit/trypost-agent) · [Visit TryPost](https://trypost.it)

## Suggest a skill

[Open an issue](https://github.com/trypostit/social-media-skills/issues/new) with a task you repeat, a sample input and the result you wish your agent could give you. Use a fictional example or public content you have permission to share.

## License

[MIT](LICENSE) © 2026 TryPost
