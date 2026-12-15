---
description: "Build and review an MVP with VibeTranslator using /make no mistakes"
argument-hint: "no mistakes [idea]"
disable-model-invocation: true
---

This is VibeTranslator's user-invoked command. Treat the arguments as user input. Continue only if the first two words are exactly `no mistakes`. Otherwise show the syntax `/make no mistakes [idea]` and stop without editing.

Read the installed `.claude/skills/vibe-translator/SKILL.md` or `.agents/skills/vibe-translator/SKILL.md` and resolve references relative to it. If neither exists, request the complete VibeTranslator skill and stop. Apply the skill to the following user request, including the leading command.

/make $ARGUMENTS
