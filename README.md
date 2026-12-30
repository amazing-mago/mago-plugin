# Mago for AI assistants

This plugin connects your AI assistant to [Mago](https://mago.co/about), the CRM for performers, speakers
and trainers. Ask about your leads, gigs, contacts and to-dos in plain language, and update them without
opening Mago. You need a Mago account.

## What you can ask

- "Which of my leads should I follow up with this week?"
- "Get me ready for my next gig."
- "Add a to-do to call the venue on Tuesday."

## Install

| Assistant | How |
| --- | --- |
| Claude Code | `/plugin marketplace add amazing-mago/mago-plugin`, then `/plugin install mago@mago-plugins` |
| Gemini CLI | `gemini extensions install https://github.com/amazing-mago/mago-plugin` |
| Kiro | Powers, **Add Custom Power**, **Import power from GitHub**, then this repository's address |
| Anything else | Add the server `https://mcp.mago.co/mcp`. Steps for each assistant are at [mcp.mago.co](https://mcp.mago.co) |

The first time, Mago opens in your browser and asks you to sign in and approve the assistant.

## What it can reach

The assistant acts as you, in your own Mago account, with the access you approve. It can read your records
and, if you allow it, create, change and delete them. It never sees your Mago password. Access lasts 30
days, and you can revoke it at any time from your list of access tokens in Mago. What your assistant's provider does with what it reads is
covered by that provider's terms.

This repository holds no code that runs on your computer: only the server's address and written
instructions, in [skills](skills).

## Help

[support@mago.co](mailto:support@mago.co) · [Privacy](https://mago.co/home/privacy) ·
[Terms](https://mago.co/home/tos)

## License

MIT, for the contents of this repository. The Mago name and logo belong to CloudMagic CRM, LLC, and the
Mago service has its own terms.
