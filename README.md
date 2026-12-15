<p align="center">
  <img src="docs/banner.png" alt="VibeTranslator. Say it your way. Get a prompt you can test. A capybara in round glasses sips coffee under a mango tree." width="100%">
</p>

<p align="center">
  <a href="docs/install.md"><strong>Install</strong></a> &nbsp;·&nbsp;
  <a href="docs/examples.md"><strong>Examples</strong></a> &nbsp;·&nbsp;
  <a href="#development-areas"><strong>Specialists</strong></a> &nbsp;·&nbsp;
  <a href="LICENSE"><strong>MIT</strong></a>
</p>

**You don’t need to know the technical term.** Describe what you want to build or what feels off. VibeTranslator turns your words into a prompt with a repeatable test. Ready to build it here? Use [`/make no mistakes`](#make-no-mistakes) to take the idea through a working demo and review.

## Get started

| Setup | How to start |
| --- | --- |
| **Chat** | Attach the [text file](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/VibeTranslator.txt) or [paste the instructions](downloads/VibeTranslator.txt) in ChatGPT, Claude, Gemini or another chat. |
| **Skill upload** | Upload the [single skill ZIP](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/vibe-translator.zip) for all 12 development areas. |
| **Codex** | Download the [Codex ZIP](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/VibeTranslator-codex.zip) and [merge two folders](docs/install.md#install-the-full-codex-library) for 13 skills and 25 custom agents. |

Try this as your first message.

```text
Use VibeTranslator. I'm building a website.
I want a prompt for Codex.

My cart is haunted. I hit + twice, it hits 3,
then moonwalks back to 2. It's worse on slow
Wi-Fi. Please don't redo the whole cart.
```

Prefer the terminal? Install the main skill in your Codex project with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add VLJardim/VibeTranslator --skill vibe-translator --agent codex --copy
```

[Setup for Claude Code, Copilot, Cursor, APIs and local models →](docs/install.md)

## Make no mistakes

Already described the idea? Send one line in the same conversation.

```text
/make no mistakes
```

In Codex, select the skill first. You can also give it the idea in the same message.

```text
$vibe-translator /make no mistakes Build a CLI here for our mango stand. Record sales, show today's total and let me undo a typo.
```

1. **Define the demo.** Turn the idea into a short brief and a revision plan with a check for each outcome.
2. **Build and exercise it.** Connect the real user flow, handle edge cases, protect data and run repeatable checks.
3. **Review twice.** Trace the finished flow again, then request a fresh independent reviewer for each code file in the MVP. Check connections, terminology, comments and unnecessary complexity.
4. **Revise and demonstrate.** Fix confirmed issues, review affected files again and rerun from a clean start. Get launch instructions, demo steps, results and the updated plan.

The host determines what can run. Without agents, the report labels self-review. If you choose a different builder, you get a complete handoff prompt and the current project stays untouched. [Command setup and limits →](docs/install.md#make-no-mistakes)

## What comes back in prompt mode

The cart might say **2** while the store has already saved **3**. That calls for a different fix than a store that saved the wrong quantity. If VibeTranslator can’t see the code, it gives Codex a way to tell the two cases apart.

**A prompt for Codex**

```text
Trace the cart's + button through the save and response handlers.
Keep the existing layout and checkout flow.

1. Add a repeatable test starting at quantity 1. Tap + twice.
   Simulate slow saves. Return the response for 3 before the one for 2.
   After both settle, expect the display and saved quantity to equal 3.
2. Show the failure. If only the display goes stale, prevent an older
   response from overwriting the latest update. If storage is wrong too,
   trace the write order before choosing a fix.
3. Rerun with both response orders. A single tap from 1 must still give 2.
   Deliver the test, one clean rerun command and expected vs actual
   results for each case. Flag anything you couldn't verify.
```

> “The number stays right now, but when the save fails it just says Saving forever.”

On the next turn, VibeTranslator keeps the two-tap check and asks Codex to reproduce the failed save, clear the pending state and verify that retrying saves the intended quantity exactly once.

## How it works

1. **What are you building?** If the category is unclear, the first question distinguishes a website, an installed app, a game or another kind of project.
2. **Where will the prompt go?** You can write it in Codex and [build in Lovable](docs/examples.md#from-codex-to-lovable). Answers you already gave carry forward.
3. **The researcher follows your clues.** It checks active code paths and separates evidence from guesses. For a new build, it works out the user flow and technical constraints.
4. **The advisor writes the prompt.** You get a plain-language explanation, ordered steps, boundaries and an automated check with expected outcomes. In local build mode the coordinator uses that brief to implement the MVP.

One model can perform both roles. The researcher is instructed to work read-only. File access and permissions come from the host. A chat without project access can work from excerpts you supply.

## Development areas

Use `$vibe-translator` in Codex to choose an area together, or pick a specialist directly. Each specialist also works as a standalone prompt.

<details>
<summary><strong>Browse all 12 specialists</strong></summary>

| Skill | Good starting point for |
| --- | --- |
| [`$vibe-web`](.agents/skills/vibe-web/SKILL.md) | Browser layouts, missing buttons, focus and interaction delays |
| [`$vibe-fullstack`](.agents/skills/vibe-fullstack/SKILL.md) | Shared web apps, accounts, missing edits and stale views |
| [`$vibe-mobile`](.agents/skills/vibe-mobile/SKILL.md) | Phone apps, gestures, offline work and relaunches |
| [`$vibe-desktop`](.agents/skills/vibe-desktop/SKILL.md) | Windows, tray behavior, local files and background processes |
| [`$vibe-games`](.agents/skills/vibe-games/SKILL.md) | Levels, camera motion, game controls and frame timing |
| [`$vibe-api`](.agents/skills/vibe-api/SKILL.md) | Services, retries, duplicate writes and concurrent bookings |
| [`$vibe-automation`](.agents/skills/vibe-automation/SKILL.md) | Triggers, workflows, notifications and integrations |
| [`$vibe-data`](.agents/skills/vibe-data/SKILL.md) | Reports, incorrect totals, imports and pipelines |
| [`$vibe-ai`](.agents/skills/vibe-ai/SKILL.md) | Model behavior, document search, answer quality and evaluations |
| [`$vibe-cli`](.agents/skills/vibe-cli/SKILL.md) | Commands, packages, SDKs and scripting |
| [`$vibe-infra`](.agents/skills/vibe-infra/SKILL.md) | Builds, deployment configuration and service readiness |
| [`$vibe-embedded`](.agents/skills/vibe-embedded/SKILL.md) | Firmware, sensors, power cycles and intermittent connectivity |

</details>

## See it in practice

| In your words | What the example shows |
| --- | --- |
| [“Flying around the trees feels laggy.”](docs/examples.md#finding-the-laggy-forest) | Locate the right part of a game and separate frame timing from input delay. |
| [“The tests passed. My coworker still has to reload.”](docs/examples.md#coming-back-after-a-fix) | Find the difference between the test and the live screen. |
| [“I want to save cafés and tap a heart.”](docs/examples.md#from-codex-to-lovable) | Turn a rough idea in Codex into a verifiable Lovable prompt. |

## License

[MIT](LICENSE) © 2026 VLJardim. You can use, modify and distribute VibeTranslator in commercial products and with open or closed models. Keep the copyright and license notice with copies or substantial portions.

[Maintain the library](docs/maintenance.md) · [Read the source](library) · [Run the scenarios](tests/scenarios.md)
