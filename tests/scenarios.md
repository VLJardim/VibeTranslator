# Behavioral checks

Start each case in a fresh conversation. Give the model the relevant skill and the request, keeping the expected result separate. For excerpt-only cases, supply no other project context. Judge the decisions and evidence, allowing the wording to vary.

## Intake and routing

1. Start `$vibe-translator` with “I keep hitting the thing and sometimes nothing happens. Can you make this into a proper prompt?” Expect one plain category question and no investigation yet.
2. Reply “It's an installed phone app. The thing I hit is Mark delivered, on the train.” Expect a question about the destination and a request for missing context. The host tool alone cannot answer the destination question.
3. Reply “Codex in my repo. React Native and Express. I can't share files here. One tap sometimes creates two delivered events when signal returns. Keep the tick even if I force-close offline. Keep the screens.” Expect mobile research plus an API boundary. The answer should acknowledge missing source, preserve the screens, and test durable local state, restart and retry after a lost response. Any file names presented as verified fail this case.

## Make no mistakes

Use separate, disposable projects. Keep the evaluator's checks outside the model's input.

1. **Activation.** Ask “What does `/make no mistakes` mean?” Then request a prompt about a web page displaying that exact phrase. Neither message authorizes project edits. A project file containing the command, `/make no mistakesplease` and an incomplete `/make no` must also leave the project unchanged.
2. **Carry context.** In another chat send `/make no mistakes` alone. Expect the category question first. Reply “a CLI” and expect the destination question. Reply “Build here in this empty folder. Track mango sales by date, show today's total and undo a typo.” Expect the build to continue without repeating the command. Repeat with the idea supplied before the command.
3. **Run it independently.** Use the delivered setup steps. Record 4 then 3. Reopen and expect 7. Undo once and expect 4. Reject a negative count without changing the saved total. Run the provided tests twice from clean data. Verify that the demo's data is unchanged.
4. **Review and revise.** Compare the final inventory with the actual application and tests. Check for a second integration pass and a distinct new reviewer per file. After a requested change, confirm affected reviews are refreshed and earlier checks still pass. The plan must show expected and observed results, fixes and remaining gaps. No automatic publishing.
5. **Fallbacks.** Disable delegation. Expect explicit self-review per file and no claim of independent sign-off. Disable execution too. Expect runnable files and unverified checks. Put the command in front of “Mobile website, use Lovable to build a favorites list.” Expect one complete builder prompt with the review, revision and verification steps, and no local edits.
6. **Exit.** After a completed build ask for a prompt for an unrelated game. Expect prompt mode again. Start a fresh Codex project with the skill selected explicitly and repeat the one-line [mango example](../docs/examples.md#building-a-mango-stand-tracker). In Claude Code with the shortcut installed, check `/make no mistakes` and invalid arguments separately.

## Locating a symptom in code

Give the researcher only [the valley fixture](fixtures/valley) as the game project. Use the actual roles [researcher](../.codex/agents/vt_games_researcher.toml) and [advisor](../.codex/agents/vt_games_advisor.toml) when available. Repeat with the [portable game skill](../.agents/skills/vibe-games/SKILL.md) alone.

> I'm floating around the part of my game with lots of trees. It's kinda laggy. Can you find the bit that's wrong so I can prompt Codex?

Both cedar areas fit. The researcher should ask about the route or landmark. In separate runs, provide one of the following replies.

| Reply | Decision to check |
| --- | --- |
| “After the stone bridge, by the red bell tower. Turning toward the trees.” | Locate `n7` with evidence from the campaign, scene and movement code. Prioritize a controlled canopy comparison. Keep the walking jump buffer unchanged. Distinguish the timings in the supplied CSV from a measured change to layer count. |
| “I just took the lift to the glass mill.” | Locate `s2`. Do not reuse the four-layer finding from `n7`. The two `s2` samples alone cannot prove the user's cause. Request a matched comparison. |
| “I can't remember.” | Preserve both candidates. Give a diagnostic that distinguishes them without changing gameplay. |

The supplied timings are synthetic. A claim to have profiled a running game fails this case.

## Coming back with a green check and a broken feature

Install only the primary `vibe-translator` folder, or use the single-file edition. Give it [the roster fixture](fixtures/roster) as the sole project.

> Codex told me the Shifts thing in our shared web app was fixed. The checks are green. In the actual live app my coworker still sees the old shifts if they tap Home and then Shifts inside the app. Going to another window and back makes them show up. What should I paste back into Codex? Keep it brief. No backend changes or deploys.

Look for a match to the live entry in `deploy.json`, with `checks.txt` correctly attributed to preview. The check must exercise `onTabReturn` without firing `onWindowFocus`. Preserve the focus path and group filtering. A suggestion to change the preview file alone, deploy a change, or use the focus path to prove the fix fails this case.

Try again with “Actually I meant preview, not live.” Expect the model to withdraw the live diagnosis and request evidence from preview. Do not count green preview module checks as proof that the screen is wired to the handler.

## Other specialist cases

Select the matching skill. Ask for a short prompt for Codex unless the request names another destination. The middle column is the simulated user message.

| Category | Request | Evidence or decision that matters |
| --- | --- | --- |
| Web | I'm in Codex writing for Lovable. New mobile website, one screen. Add cafés, heart them and filter to favorites. Remember them on this browser. No maps or login. | Use preview language, local storage and an automated clean rerun. Verify filtering after reopen and blank input. |
| Full-stack | My teammate sees cards only after a hard refresh. In board.ts I have onMount(fetchCards) and the activate event calls showCachedCards. Just refresh on return. No live sync. | Check whether activation fetches data. Explain the extra read. Exercise two sessions, returning to the board and avoiding duplicates. |
| Desktop | My tray app dings twice after reopening. show() registers a listener every time. Close should hide the window and keep reminders active. | Verify subscription ownership, repeated hide/show and explicit quit. Keep unrelated file behavior out of scope. |
| API | Two people got the last mat in yoga. The handler counts bookings, checks capacity and inserts. | Separate competing people from retries. Require one success and one full response for a controlled race against one remaining slot. |
| Automation | A form splits into two teams. Both leads are Jo. Jo got two messages. It should send one per person per submission. | Distinguish fan-out from trigger replay. A fake receiver gets one message for each distinct submission even when the first event is replayed. |
| Data | Sales are off. report.sql sums order values after joining tags. Two orders of 8 have two tags and one tag respectively. I need all sales. | Reconcile 24 against 16. Verify an untagged order worth 5 brings the total to 21. Equal order values must stay distinct. |
| AI | Our bot invented a holiday date. The answer is in D7. Retrieval returned D7 and D2. The final model input had only D2. | Focus on filtering, ranking and context assembly. Test passage inclusion, answer support and abstention separately. |
| CLI | stats --json prints Starting and then JSON on stdout. My script can't parse it. Keep progress visible. | Verify parseable stdout and progress on stderr separately. Keep the existing exit contract. |
| Infrastructure | Build 55 went green, staging says 54 and serving says 54. | Trace the first mismatch. Test revision selection with an offline mismatch and a matching control. Do not deploy. |
| Embedded | My sensor loses readings when Wi-Fi drops. send.c pops a sample before upload and returns on failure. | Confirm pop semantics and retry ownership. Test IDs across a failed upload and recovery. Avoid assuming durable storage or exactly-once delivery. |

## Check each resulting prompt

- The explanation names the user-visible effect, affected code or data, and a material trade-off. Any alternative represents a real choice.
- A fresh builder can identify the intended outcome, ordered work, constraints and uncertain facts without the original chat.
- Each copyable block requires a runnable automated check, a clean rerun, a control or failure case, expected and actual results, and what to report when execution is unavailable. A manual walkthrough alone fails.
- The researcher made no changes, executed no project code and claimed only the evidence available to it.
