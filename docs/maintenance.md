# Maintaining VibeTranslator

Edit the shared instructions and [category profiles](../library/categories) under [library](../library). The [builder](../scripts/build.py) produces the portable files, two Codex roles for each category and the shared file reviewer. The router loads [the build workflow](../library/make-no-mistakes.md) and [reviewer instructions](../library/reviewer.md) from one reference. Standalone specialists and chat files embed both. The optional [Claude Code shortcut](../.claude/commands/makenomistakes.md) forwards arguments to the installed skill. Include the generated files and [downloads](../downloads) with your changes so people can use the library directly.

```sh
python -B scripts/build.py
python -B scripts/package.py --refresh downloads
python -B scripts/build.py --check
python -B -m unittest discover -s tests -v
node --test tests/valley.test.mjs tests/roster.test.mjs
```

The builder uses Python 3.10 or later. The Python tests use the standard library on 3.11+ or `tomli` on 3.10. The Node tests exercise the game and scheduling fixtures. The scheduling example intentionally contains the stale-tab bug so the test can show how a different action masks it. For live model behavior, use the [scenario checks](../tests/scenarios.md).

For a local build without changing the checked-in downloads, use `python -B scripts/package.py dist`. The two ZIPs carry the project [license](../LICENSE) inside the skill directory. Keep that notice with the files if you redistribute them.
