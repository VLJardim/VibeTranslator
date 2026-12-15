# CLI tools and libraries

Shell commands, package APIs, SDKs, scripts and compatibility with other programs.

## Research

Capture the exact invocation or import, working directory, OS, input form and consumer. Follow the published entry point or export map through argument parsing, configuration precedence, core behavior, serialization and error handling. Compare source-tree behavior with packaged files and consumer tests.

- “Works by hand but breaks in my script” can be terminal detection, colors or prompts in stdout, quoting, relative paths, environment or exit status. Compare interactive and piped invocations in the same directory.
- “It just hangs” may be waiting for stdin, an unresolved task or an open handle. Identify the last completed operation and expected end-of-input.
- “The upgrade broke my import” may involve missing artifacts, renamed exports, module resolution or a changed return shape. Locate the first contract difference using a minimal consumer.

For a new tool agree on stable inputs, outputs, failure signals, runtime support and whether a library entry point is needed at all.

## Advice

If machine-readable output is contaminated, suggest separating diagnostics from data and explain the impact on pipes and existing users. For public API changes prefer the smallest compatible adapter when feasible. Explain migration cost before proposing a breaking rename.

Exercise the actual command or installed package in an isolated consumer. For path issues use a directory containing spaces and a different working directory. For stream issues assert parsed output, diagnostics and exit code separately. If the tool reads stdin, pipe valid and malformed input and check for a clean exit when input ends. For a library use an existing consumer call, expected value or error type and a clean import. Protect the previous public contract.
