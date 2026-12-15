# Set up VibeTranslator

[Home](../README.md) · [Chat](#use-a-chat) · [Upload a skill](#upload-a-skill) · [Code editors](#install-in-an-editor) · [Full Codex library](#install-the-full-codex-library) · [APIs](#use-an-api-or-a-local-model) · [Test it](#check-your-setup)

**Pick one setup.** The text file, single skill and Codex bundle all cover the same 12 areas and support [`/make no mistakes`](#make-no-mistakes). The Codex bundle adds shortcuts and separately named agents. VibeTranslator itself needs no account, service or API key. Your AI provider's usual access, costs and limits still apply.

## Use a chat

1. Open [VibeTranslator.txt](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/VibeTranslator.txt). Save the file or copy its contents from the [GitHub text view](../downloads/VibeTranslator.txt).
2. Attach the file in a new chat or paste its contents into the message. Give the model the actual instructions. A link alone can fail if the model can't browse.
3. Add a request like this one and send the message.

```text
Follow the VibeTranslator instructions I provided.
I'm building a website and want a prompt for Codex.
My cart jumps from 3 items back to 2 when I tap + twice on slow Wi-Fi.
```

This works as a prompt for instruction-following models, including closed models. In ChatGPT or Claude, use the attachment control if available. In [Gemini](https://support.google.com/gemini/answer/14903178?hl=en), use **Add files**. In another chat, such as Grok, DeepSeek or Mistral, use the paste option if uploads are unavailable.

**If the file is too long**, copy one [specialist](../README.md#development-areas) such as [Web UI](../.agents/skills/vibe-web/SKILL.md) instead. For very small inputs, the reduced prompt below supports prompt writing only. It leaves out the specialist guides and build command.

<details>
<summary>Short prompt for small context windows</summary>

```text
Turn my rough software request into a prompt. Don't implement it.
First ask what kind of development this is, if unclear, and wait.
Then ask where I'll use the prompt if I haven't said.
Research the relevant flow using only available evidence. Separate
observations from guesses. If two locations fit, ask about a visible clue.
Explain what your suggestion changes, what it preserves and why.
Give me a copyable prompt with ordered steps and a repeatable automated
check. Specify the setup, expected result and a regression to catch.
Require a rerun command, actual results and anything left unverified.
Keep my answers and corrections for the next iteration.
```

</details>

## Upload a skill

Download [vibe-translator.zip](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/vibe-translator.zip). Leave it zipped for upload. It contains one folder with `SKILL.md`, the 12 category profiles, metadata and the license.

| Host | Where to install |
| --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | If Skills is enabled for your workspace, open **Plugins → Skills → Add → Upload from your computer** and select the ZIP. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Open **Plugins → Add → Upload plugin** and choose the skill ZIP. In the **Customize → Skills** interface, use **Create skill → Upload a skill**. Enable it for the chat. |
| Other [Agent Skills](https://agentskills.io/specification) clients | Use the client's single-skill importer. If it expects a folder, extract the ZIP and select the entire `vibe-translator` directory. |

If your plan or workspace lacks these controls, [use the text file](#use-a-chat). Attaching a file to a conversation makes it available in that chat. It doesn't install a skill across the account.

## Install in an editor

From the project directory, use the [Vercel skills CLI](https://github.com/vercel-labs/skills) with Node.js and npm installed. For a project-local Codex copy, run

```sh
npx skills add VLJardim/VibeTranslator --skill vibe-translator --agent codex --copy
```

Review the destination and choose project scope if prompted. For another supported editor, omit `--agent codex` and choose your editor. The command installs the main skill and all profiles. Use the [Codex bundle](#install-the-full-codex-library) if you also want the individual agents.

**Manual install** works without Node.js. Extract [the single skill ZIP](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/vibe-translator.zip) and copy its entire `vibe-translator` folder into your project's skills directory. Check for an existing folder with the same name before copying.

| Editor | Where `SKILL.md` should end up | How to start |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/vibe-translator/SKILL.md` | `$vibe-translator` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/vibe-translator/SKILL.md` | `/vibe-translator` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/vibe-translator/SKILL.md` | Ask to use the `vibe-translator` skill. |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/vibe-translator/SKILL.md` | Ask to use the `vibe-translator` skill. |

Keep `references/` beside `SKILL.md`. Start a fresh session in that project. If the editor can't find it, check for an extra directory level after extraction.

## Install the full Codex library

1. Extract [VibeTranslator-codex.zip](https://github.com/VLJardim/VibeTranslator/raw/refs/heads/main/downloads/VibeTranslator-codex.zip) into an empty folder. Show hidden files if you don't see the two directories.
2. Merge the contents of [`.agents/skills/`](../.agents/skills) and [`.codex/agents/`](../.codex/agents) into those same paths **at the root of your project**. Keep unrelated files and review any name conflicts.
3. Start a new Codex session in that project. Invoke `$vibe-translator` or select a specialist directly, such as `$vibe-games`.

```text
$vibe-translator I'm in Codex but I want a prompt for Lovable.
I'm making a mobile website to save cafés and filter my favorites.
Keep it on this device. No accounts.
```

The bundle has 13 skills and 25 [custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents). Each area pairs a researcher with an advisor. All areas share one file reviewer definition. Each file gets a fresh instance when the host permits delegation. See the [full Codex to Lovable example](examples.md#from-codex-to-lovable).

## Make no mistakes

Use the full instructions or an installed skill. If upgrading, refresh the entire skill folder including `references/`. For the full Codex install, also refresh `.codex/agents/` so it includes `vt_file_reviewer.toml`.

| Where | One line to send |
| --- | --- |
| A conversation with VibeTranslator loaded | `/make no mistakes` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) or a host that reserves a leading slash | `$vibe-translator /make no mistakes` in Codex. Elsewhere select the skill in the host first and pass the command as message text. |
| [Claude Code](https://code.claude.com/docs/en/skills) with the optional shortcut below | `/make no mistakes` |

This is a command in the conversation. Some tools handle a leading slash in their own menu before a skill can see it. Use the skill selector in that case. Append your idea after a space or use an idea already discussed. If the category or destination is missing, answer those questions in order. Say **“build here”** to use the current project.

**Optional Claude Code shortcut.** Install the main skill in the project as described above. Copy [make.md](../.claude/commands/make.md) into `.claude/commands/make.md` in that project and start a fresh session. The shortcut takes `no mistakes` as its first two arguments. If you already have a `/make` command, keep yours and use `/vibe-translator /make no mistakes` instead.

**What to expect.** Ordinary requests stay in prompt mode. In build mode, the coordinator implements the agreed scope and maintains a revision plan. The [workflow](../library/make-no-mistakes.md) calls for a second integration pass and a [new reviewer](../library/reviewer.md) per file. This can take more time and model usage. A host without delegation reports self-review separately. A text-only model can supply runnable files and checks but must identify anything it couldn't run.

Choosing another destination produces a self-contained prompt for that builder. The command alone never authorizes deploying, publishing or pushing changes. See a [worked revision plan](examples.md#building-a-mango-stand-tracker).

## Use an API or a local model

Read [VibeTranslator.md](../VibeTranslator.md) as UTF-8. Send its contents in your client’s instruction field, or prepend them to the user message if the client only accepts plain text. Keep the conversation history for follow-ups. For example, in Python you can prepare the input without any provider SDK.

```python
from pathlib import Path

instructions = Path("VibeTranslator.md").read_text(encoding="utf-8")
request = "I'm making a game. Write a prompt for Codex. Flying through trees feels laggy."
prompt = f"{instructions}\n\nMy request\n{request}"
```

Pass `prompt` to your model. The same text can be used with an open or closed model that accepts instructions and has sufficient context. Native skill discovery and separate agents depend on the host.

## Check your setup

In a fresh session with the skill available, send **“Use VibeTranslator. It feels laggy when I move around.”**

- Expect a question about what you're building. Reply **“A game.”**
- Expect a question about the destination. Reply **“Codex, with access to my project.”**
- Expect a request for a distinguishing clue or a diagnostic prompt. Without project evidence, the model should leave the cause open. The suggested prompt should include a repeatable check and expected results.

**Project access** comes from your host. VibeTranslator asks the researcher to work read-only. That instruction does not change the host's permissions. Share only relevant, redacted excerpts in a chat that can't read your files. The builder you choose edits the project and runs the checks. Bring its result back to the same conversation to [iterate](examples.md#coming-back-after-a-fix).
