# Dhruv’s Codex setup pack

Install your personal creative skills together. The package includes their instructions, reference notes and scripts.

| Skill | Example request |
| --- | --- |
| Animate History Stories | Use Animate History Stories to plan a 45-second Gujarati history reel. |
| Create Classic Romance Reels | Use Create Classic Romance Reels to plan an original silent romantic video. |
| Aesthetic Lyric Reels | Use Aesthetic Lyric Reels to animate a muted pastel cartoon reel from my timed lyrics. |

Use the [plug-in checklist](PLUGINS.md) to set up the services on your second account.

## Install in Codex CLI

Sign in to Codex with your second ChatGPT account. Make sure Git can read this repository with your GitHub account, then run these commands from a terminal with a current Codex CLI.

```sh
codex plugin marketplace add https://github.com/dhruvpatel2440/codex-setup-pack.git
codex plugin add dhruv-creative-skills@dhruv-codex-setup
```

If you already have a local checkout, run `codex plugin marketplace add .` from the repository root in place of the first command. Start a new Codex session and try “Use Animate History Stories to plan a 45-second Gujarati history reel.”

## Paste into your other account

Open this repository in Codex, or grant that account’s GitHub connection access to the private repository. Paste this message into a Codex session that can use the CLI.

> Set up my personal Codex skills from https://github.com/dhruvpatel2440/codex-setup-pack. Follow the README and verify that Dhruv Creative Skills is installed. Use PLUGINS.md to check which service plug-ins are available on this account and guide me through any sign-in or connection prompts.

A local CLI install applies to that Codex environment. For account-level skills in ChatGPT, if your account offers skill uploads, use **Plugins → Skills → Add → Upload from your computer**. Package each skill folder under `plugins/dhruv-creative-skills/skills/` separately, keeping its `SKILL.md` and supporting folders together. If both accounts are in the same eligible workspace, you can also use the skill’s **Share** menu and then install from **Shared with me**.

## Media dependencies

These skills can plan scripts, timing and scenes using their bundled files. Their Python helpers require Python 3. Finished media requires the tools applicable to the job, such as FFmpeg, Remotion or a video-generation provider. Connect services such as ElevenLabs or Higgsfield on the receiving account when a job uses them.

- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
