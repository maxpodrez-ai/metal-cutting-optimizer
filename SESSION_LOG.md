# SESSION_LOG

Свежая запись — сверху.

---

## 2026-12-11 — Session 29: polishing — a row deletion hint and a Waste tooltip

**Done**
- `app.py` (`e88ccb5`): under the order table, `st.caption` explains how to delete a row; the Waste metric got
  `help=` — remainders plus metal lost in saw cuts, as a share of all bars used. Two items from the buffer-week
  polishing list done early.
- Step 2, a "Reset to example" button, explained but not started: the session stopped after step 1.

**Learned**
- `st.caption` shows small grey text; `help=` on a widget or metric adds a "?" icon with a tooltip.
- Code order should match screen order: the hint goes right after `st.data_editor`, even though a loop in between
  draws nothing.
- English: "to its left", not "on a left"; "the trash icon" (Streamlit), not "Recycle Bin" (Windows); no "please"
  in interface hints; a tooltip is read on its own, so it needs a full sentence, not "is a sum of …".

**Next time (Wed 16.12)**
1. "Reset to example" button: a counter in `st.session_state`, the counter in the `key=` of `st.data_editor`,
   a callback passed to `on_click`. Then run the tests: `test_app.py` finds Calculate as `at.button[0]` — a new button
   above it shifts the index (give Calculate a `key` and find it by key).
2. CSV export with column headers a shop can read.

---

## 2026-12-10 — Session 28: stage 8 closed — code clean-up, MIT license, LinkedIn profile

**Done**
- `app.py` (`cbd07f3`): imports grouped as PEP 8 says (third-party, then local, alphabetical), one quote style.
- README (`eb0dc54`): Results summary rewritten — the fact first (one bar saved in 4 of 5 orders, lower bound
  in every order), the advice to the shop second.
- `LICENSE` (`dadcf99`): MIT.
- LinkedIn profile checked against the repo: About said 33 tests and "a public demo is next" (now 40 tests, live
  app); the old "Stage 4" post in Featured replaced with the new one; cities aligned between headline and About.
- Stage 8 closed a day early: README with results, screenshot and demo link, the post, clean code, all tests green.

**Learned**
- A repo without a license is "all rights reserved"; MIT lets others reuse the code if they keep the copyright notice.
- `st.error` turns its argument into a string itself; `str(e)` is more explicit.
- A profile goes stale faster than code: after each milestone, check that the numbers in About and Projects match.
- English: two verbs joined by "and" share one subject ("a shop should use that plan …, and reaches" made the shop
  reach the lower bound); "more than 280+" says "more" twice; a commit message says what changed ("Tidy up imports
  in app.py", not "Clean-up").

---

## 2026-12-09 — Session 27: stage 8 — app screenshot in the README, LinkedIn post

**Done**
- `greedy.py` (`5563634`): the last two Russian comments translated; no Russian left in the code.
- README: an app screenshot under the live demo link (`docs/app.png`: order input, metrics vs. FFD, table and diagram).
  A PNG instead of a GIF: nothing to install. Three commits (`7a1146c`, `a114276`, `1ff5f9b`): the first two changed
  only the README and pointed to a file that was not in git; checked on GitHub after the push.
- LinkedIn post: two drafts by the user, reviewed — problem, solution, result (8 → 7 bars on the sample order with
  3 mm kerf; one bar saved in 4 of 5 test orders without kerf), links. A landscape crop of the screenshot for the feed
  (metrics, table, diagram); it stays out of the repo.

**Learned**
- An image in the README is a file of its own: the path may work locally while the file is still untracked (`??`).
  Commit both, then check the page on GitHub after the push.
- Markdown image: `![alt text](path)`, the path relative to the README; the alt text says what the image shows.
- PEP 8: two spaces before an inline `#` comment, one after it.
- LinkedIn does not render Markdown: plain URLs, each on its own line. Tall images get cropped in the feed, so the post
  needs a landscape crop. Links stay in the body; 2–3 specific hashtags at most.
- `.git/info/exclude` ignores a file on this machine only, without changing `.gitignore`.
- English: "stock bar length", not "length of bars from stock"; a noun used as an adjective stays singular
  ("part length"); "cut the parts of an order", not "cut an order"; "with as little waste as possible", not
  "with less waste" (less than what?); keep numbers in one style within a paragraph.

**Next time (Thu 10.12)**
1. LinkedIn profile: the project in Featured and Projects, the skills actually used (Python, OR-Tools, Streamlit,
   pytest, Git). The user edits the profile; review of Headline/About on request.
2. Optional README touch: in Results, the fact first (one bar saved in 4 of 5 orders), the advice second.
3. Stage 8 wrap-up: a final look at the code and the README as a recruiter would see them.

---

## 2026-12-07 — Session 26: stage 8 started — GitHub About, Results in the README

**Done**
- GitHub "About": the app link as Website and 7 topics (`cutting-stock`, `optimization`, `or-tools`, `cp-sat`, …).
- `compare.py` (`ca06694`) prints the summary as a Markdown table, so the numbers in the README are reproducible.
- README (`f250bca`): a Results section — 5 orders, 6000 mm bars, no kerf; the optimal plan reaches the lower bound
  in every order and saves one bar (6000 mm of metal) compared with FFD in 4 of 5 orders.
  Two leftovers (an empty bullet, "a waste") fixed afterwards.

**Learned**
- A Markdown table is a block of its own: it needs an empty line before and after, and it cannot continue a list
  item — otherwise GitHub shows the pipes as plain text. The GitHub Markdown API renders a snippet for a quick check.
- An f-string needs braces only to insert a value; `f"{'Order'}"` is just `"Order"`.
- If the optimum equals the lower bound, it is proven optimal — no plan can use fewer bars.
- English: "part", not "detail"; no "most optimal"; "waste" is uncountable (no "a"); "and" only before the last item
  of a list; a concrete number convinces more than advice.

**Next time (Wed 9.12)**
1. A screenshot or GIF of the app in the README.
2. LinkedIn post: the user writes the draft, then review.
3. Optional README touch: in Results, the fact first (saves one bar in 4 of 5 orders), the advice second.

---

## 2026-12-04 — Session 25: publication — the repo and the app are public

**Done**
- Privacy check before going public: the tracked files and every revision in the git history were scanned. Only the
  GitHub account name and the noreply email; no personal data.
- Decisions: `CLAUDE.md` stays public, its "Кто я" section rewritten neutrally in English ("About me"); the Russian
  `SESSION_LOG` entries are published as they are, a translation is planned for the buffer week.
- `requirements.txt`: the direct imports are pinned too — `altair==6.3.0`, `pandas==3.0.6`.
- README rewritten for publication: live link, features, an example with numbers (FFD 8 bars / 20.0 % waste vs.
  optimal 7 bars / 8.6 %), the model, why the kerf allowance is exact, how to run the app and the tests, file structure.
- The GitHub repo and the Streamlit app are public. Checked from outside, without signing in: the GitHub page shows
  "Public" and the API `private=false`, the last commit is `97ce34d`; the app opens and calculates 7 / 8.6 % / 6000 mm.
  **Stage 7 milestone reached: public link on 4.12.**

**Learned**
- Git history is public too: whatever was ever committed stays visible after the repo goes public, so the scan has to
  cover all revisions (`git grep` over `git rev-list --all`), not only the current files.
- GitHub answers 404, not 403, for a private repo you cannot see — "not found" can mean "not allowed".
- Check visibility from outside (API without a token, a browser without a login): a screenshot of a settings page
  can belong to another repo — Danger Zone looks the same everywhere.
- A change in `requirements.txt` makes Streamlit Cloud rebuild the environment; pinning the direct imports keeps the
  build reproducible.

**Next time (Wed 9.12 — stage 8, the case)**
1. GitHub "About": the app link as Website (if not done yet) and topics.
2. README: a results section (the comparison table from `compare.py`) and a GIF of the app.
3. LinkedIn post: the user writes the draft, then review.
4. Buffer week (16–18.12): the polishing list in ROADMAP + translating the early log entries and the roadmap.

---

## 2026-12-03 — Session 24: kerf segments, app smoke tests, CSV export — stage 6 closed

**Done**
- `bar_segments(bars, stock_length, kerf=0)` (`698050b`): one rule — after each part the saw cuts if metal is left,
  but no more than what is left (`min`). Kerf segments get `"kind": "kerf"`; the remainder comes from the running
  position. Tests were written first from hand-drawn cases (k = 3): `[3200, 1900]` → remainder 5106–6000 (894);
  `[2000, 3997]` → no remainder, no last cut; `[5998]` → a 2 mm kerf, no remainder; plus the joints invariant
  with kerf on the control order (shared helper `check_joints`).
- App (`eed259d`): kerf layer on the chart; the plan table is built from the same segments, and every row balances
  again: Used + Kerf + Remainder = 6000 (e.g. 5800 + 9 + 191).
- `test_app.py` (`5ea98b1`): two AppTest smoke tests — the app starts without errors; Calculate on the control order
  gives 7 bars. Mutation check: with `step=0.1` back in the kerf input both go red, and the first one names the error
  and line 14.
- CSV export (`942048d`): the segments map as `cutting_plan.csv`, `;` separator for European Excel,
  `on_click="ignore"`. 40 tests, all green. **Stage 6 closed on 3.12.**

**Learned**
- Tests first, from a hand calculation. A test whose input does not match its expected result stays red even with a
  correct function (false red) — when a test fails, check the test first.
- An invariant test (joints) passes before the feature exists: it guards against breakage; the exact cases prove the
  feature.
- pytest collects every function named `test_*` and treats its parameters as fixtures → name helpers `check_*`.
- `min(a, b)` replaces an if/else whose branches differ only in a value.
- One source of truth: the table, the chart and the CSV are all built from `segments`.
- Reusing a name inside a loop (`kerf = 0`) silently overwrites the input value — name accumulators by meaning
  (`kerf_total`). Many kerf segments per bar → `+=`; one remainder → `=`.
- Waste % = 1 − material utilization: chips + remainders. Kerf moves metal from the remainder into chips; the same
  number of bars gives the same waste %.
- AppTest is a test bench: run the script headless, click, read the elements. A bare expression (`at.exception`)
  checks nothing — only `assert` does; a file without `test_` functions gives "collected 0 items".
- PEP 8: `not seq` for an empty sequence; explicit comparison for numbers (`kerf > 0`).
- `st.download_button` reruns the script by default, and the Calculate results vanish → `on_click="ignore"`.
- Excel with German or Russian settings expects `;` in a CSV.

**Next time (Fri 4.12) — publication**
1. `requirements.txt`: pin the direct imports `altair` and `pandas` (then update the venv on the second machine).
2. Decide what stays public: the "Кто я" section of `CLAUDE.md`, the Russian `SESSION_LOG` entries; re-check the
   history for personal data.
3. Minimal README: what the app does, the link, how to run it and the tests locally.
4. Make the GitHub repo public, then the Streamlit app; open the link in a private browser window.

Polishing list for the buffer week (16–18.12), in addition to ROADMAP: a `help` text on the Waste metric (it includes
chips); the name `greedy.remainders` (gross leftover, chips included) vs the remainder after the last kerf; CSV column
headers for the shop (`Start mm`, …).

---

## 2026-12-02 — Session 23: kerf in the app, `cut_with_kerf`, re-plan after a break

**Done**
- Back after a two-week break (no sessions 20.11–1.12). Re-plan: the public link stays on 4.12; stage 7 polishing
  moves to the buffer week 16–18.12 (ROADMAP updated).
- `greedy.first_fit_decreasing(parts, stock_length)` replaces the repeated `first_fit(sorted(..., reverse=True), ...)`
  in the app, the optimizer, `compare.py`, `greedy.main` and the tests.
- `greedy.cut_with_kerf(method, parts, stock_length, kerf)`: `add_kerf` → any algorithm → `remove_kerf`. Works for both
  FFD and CP-SAT. Kerf tests simplified; a new test runs `optimal_cut` with kerf (3000 + 3000, k = 3 → 2 bars).
  34 tests, all green (`c0fb5d3`).
- App (`0191dc7`): "Saw kerf, mm" input (integer, default 3); both calculations go through `cut_with_kerf`.
  Control order at k = 3: still 7 bars / 8.6 % / 6000 mm saved.

**Learned**
- Functions are objects: pass `first_fit_decreasing` (the program), not `first_fit_decreasing(...)` (the result).
  `'list' object is not callable` means a result was passed where a function was expected.
- The same interface (`parts, stock_length` → bars) makes algorithms interchangeable; extra parameters with defaults
  (`time_limit`) do not get in the way.
- `greedy.py` must not import `optimizer.py` (circular import). Test files mirror modules — this also localizes
  failures: a broken OR-Tools does not turn the greedy tests red.
- Do not reuse a parameter name for another quantity (`stock_length` → L + k inside the function).
- `st.number_input` needs all numbers of one type (int vs float). CP-SAT is integer-only: a fractional kerf gives
  `TypeError: Linear constraints only accept integer values`. Kerf in whole mm (scale ×10 if 0.1 mm is ever needed).
- pytest does not cover `app.py`: the browser check was skipped, and the crash on start was caught by `AppTest`.
- Same number of bars → same waste %: the chips just move from the remainder into the waste.
- Commit a step before starting the next one (steps 1 and 2 ended up in one commit).

**Next time (Thu 3.12, 3 h)**
1. Kerf on the diagram and in the table: `bar_segments(bars, stock_length, kerf=0)` adds `"kerf"` segments between
   parts and before the remainder; edge case — leftover smaller than the kerf. Update the joints test; kerf layer
   on the chart; the Remainder column shows the usable piece.
2. CSV export of the cutting plan (`st.download_button`).
3. Smoke test of the app with `AppTest` (starts, Calculate runs without exceptions).
4. Close stage 6 in ROADMAP. Fri 4.12: publication (decide on public CLAUDE.md / Russian SESSION_LOG, minimal README,
   make the repo and the app public).

---

## 2026-11-19 — Session 22: cutting diagram (6c) + saw kerf as an allowance

**Done**
- Warm-up (`2a5bdba`): `bar_segments` keeps one running position; `end = start + part`. 28 tests still green.
- Step 6c (`92af4ff`): the cutting diagram in the app — Altair, one strip per bar, parts coloured by length, remainder
  grey, black outlines (so 1300 + 1300 reads as two parts), tooltip with bar/length/kind/start/end. Checked in the browser.
- Saw kerf (`d9bf0c6`), first on paper: n parts fit if `Σl + (n−1)·k ≤ L` (the cut after the last part only separates
  the remainder). Proof that the allowance trick is exact: `Σ(l + k) ≤ L + k  ⇔  Σl + (n−1)·k ≤ L`.
  So FFD and CP-SAT stay untouched: `greedy.add_kerf(parts, stock_length, kerf)` → `(parts + k, L + k)`,
  `greedy.remove_kerf(bars, kerf)` → bars with real lengths.
- 5 kerf tests in `test_greedy.py`: kerf 0 changes nothing; 3000 + 3000 needs 2 bars with k = 3 (1 with k = 0);
  2000 + 3997 fits exactly on the boundary; a 6000 part needs no cut; round trip returns all real part lengths.
  33 tests, all green.

**Learned**
- Altair is a grammar of graphics: data → mark → encoding (field → channel). Types: `:Q` scale, `:O` ordered
  categories, `:N` categories without order.
- `alt.condition` only paints a mark; the colour scale (and the legend) is still built from all values — the remainders
  showed up in the legend. Fix: two layers (`transform_filter` + `+`), channels shared via a `base` chart.
  A second `mark_bar()` replaces the first one, it does not add to it.
- A list is passed to a function as the object itself (the original drawing, not a copy): `parts[i] += k` changed the
  caller's order. An int is safe — `+=` rebinds the local name. Build a new list instead.
- Nested lists: start with `[]`, create a new inner list inside the outer loop, append it when filled.
- Test the property, not a coincidence: "the plan with kerf equals the plan without kerf" held on the control order
  only by chance; the round trip (all real lengths come back) is the real property.
- Test names must say what broke: `..._kerf0` / `..._kerf1` said nothing (and `kerf0` hid a kerf of 3).

**Next time (Fri 20.11)**
1. Kerf in the app: `st.number_input` for the kerf (min 0); run both FFD and `optimal_cut` through
   `add_kerf → algorithm → remove_kerf` (maybe one helper for the chain — it repeats in every test too).
   One test with `optimal_cut` (3000 + 3000, k = 3 → 2 bars).
2. `bar_segments` with kerf: `"kerf"` segments between parts; update the joints test.
   Bonus invariant: every bar satisfies `Σl + (n−1)·k ≤ L`.
3. Small: in `test_add_remove_kerf` use `collect_parts` instead of the manual flatten.
4. CSV export (`st.download_button`) — if time; otherwise Wed 25.11.

---

## 2026-11-18 — Session 21: step 6b done (bar segments + tests)

**Done**
- Step 6b: `cutting_plan.bar_segments(bars, stock_length)` → segments `{"bar", "start", "end", "length", "kind"}`
  per bar, the remainder only when > 0. The function fix (`end` from 0, `remainder > 0`) came in with the auto-sync
  commit `a50ed4a`; the tests in `f0e3de8`.
- `test_cutting_plan.py`, 4 tests: two exact cases compared as whole lists (`[3200, 1900]` with a remainder,
  `[3000, 3000]` without), the joints invariant on the control order (first start = 0, each start = previous end,
  last end = stock length, `length == end - start`), and "no part lost" (part lengths = the order).
  28 tests in total, all green.
- Mutation check: with Friday's bug back (`end = stock_length`) 3 of 4 new tests fail; test 3 reports
  `assert (7900 - 0) == 1900`.

**Learned**
- Assert directly where you check, not via flags: pytest then shows the failing values (`7900 - 0 == 1900`) instead
  of `assert not 1`. Flag names also tend to invert their meaning (`correct_start = 1` meant "wrong").
- Each test guards its own property: the "no part lost" test stays green with broken coordinates, and that is fine —
  it would catch a missing part instead. Together the tests cover the function.
- Filter by what you want (`kind == "part"`), not by what you exclude (`!= "remainder"`): a new kind (e.g. kerf)
  would silently slip through the second form.
- In a loop that compares neighbours, check the joint before `append`: the previous item is `[-1]`, no extra flag.

**Next time (Thu 19.11, heavy slot)**
1. Step 6c: the cutting diagram in `app.py` from `bar_segments` with Altair (one strip per bar, parts coloured,
   remainder grey).
2. Saw kerf: what changes in FFD, the CP-SAT model, `bar_segments` and the tests.
3. Optional warm-up: one running position in `bar_segments` (drop the separate `end` accumulator) — a refactoring
   under test protection.

---

## 2026-11-13 — Session 20: stage 6 started, step 6b (bar segments) in progress

**Done**
- Plan for stage 6: 6b data prep (segments with positions) → 6c Altair diagram → kerf → CSV.
  The Altair pattern (`x="start:Q", x2="end:Q", y="bar:O"`, grey remainder via `alt.condition`) was checked headless.
- Step 6b, first draft (not committed, work in progress): `cutting_plan.py` with `bar_segments(bars, stock_length)` →
  list of dicts `{"bar", "start", "end", "length", "kind"}`, plus three tests in `test_cutting_plan.py`.
- Review: **3 tests passed, but the function is wrong** — `end` starts from `stock_length`, so the first part of a bar
  ends at 9200 instead of 3200. The tests did not catch it.

**Learned**
- Green tests prove nothing until they have been red at least once: a test that checks only `len(...)` or "some segment
  starts at 0" lets a broken function through. Compare the whole result (`==` works on lists of dicts).
- The control order has no bar filled exactly to 6000 (13a + 19b + 32c = 60 has no solution), so "a segment ends at
  6000" was always the remainder — the broken part ends were never checked. Know which cases your test data covers.
- Running position: `end` is computed from `start` (`start + part`), not accumulated separately.
- `from app import …` in a test runs the whole Streamlit script and ties the test to a UI default — another IDE
  auto-import. Use a constant in the test file.

**Next time (Wed 18.11, light slot)**
1. Fix the tests first, with the current function: test 1 and 2 compare the full expected list; test 3 checks the joints
   per bar (first start = 0, each start = previous end, last end = stock length, `length == end - start`);
   add test 4 (part lengths = the order). Run pytest — tests 1–3 must go **red**.
2. Then fix `bar_segments` (`end = start + part`, `remainder` variable with `> 0`) → all green → commit.
3. Step 6c: the Altair diagram in `app.py` (Thu 19.11).

---

## 2026-11-12 — Session 19: metrics, GitHub, pilot deploy (stage 5 closed), cutting plan table

**Done**
- Step 3 (`f4ce136`): "Calculate" button; FFD and the optimum are computed only on click; three metrics vs. FFD in
  `st.columns(3)`: Bars **7 (−1)**, Waste **8.6 % (−11.4)**, Saved metal **6000 mm**. The waste formula moved into a shared
  helper `greedy.waste_stats(bars, stock_length)` → `(waste_mm, waste_pct)`, used by both `print_row` and the app.
- GitHub: private repository https://github.com/maxpodrez-ai/metal-cutting-optimizer (`origin`). Decision: GitHub is a
  **deploy mirror**; the bundle sync stays the main link between the machines; only the desktop pushes.
  History checked before the first push: one author with the noreply email, no personal data.
- Pilot deploy on Streamlit Community Cloud: **https://metal-cutting-optimizer.streamlit.app/** (private until stage 7),
  **Python 3.14**. Acceptance passed: 7 / 8.6 % / 6000 mm and the "Part 7000 mm…" error, same as locally.
  **Stage 5 closed on 12.11** (`c18a088`).
- Step 6a (`5e5e539`): the cutting plan as a table under the metrics — Bar, Parts (`3200 + 1900`), Used, Remainder.
  Check: every row Used + Remainder = 6000; Remainder total = 3600 (= waste metric); Used total = 38400 (= order).

**Learned**
- `st.button` returns `True` only in the rerun caused by the click; `st.columns`, `st.metric(delta=…, delta_color="inverse")`
  (less is better → inverse colours). Format the delta too, not only the value.
- A function that returns two values: unpack them into named variables (`waste_mm, waste_pct = …`) instead of `[0]`/`[1]`;
  the function name must say what it returns.
- Streamlit Cloud: a private repo needs GitHub access granted in Settings → Linked accounts; the default Python is 3.12 —
  pick 3.14 in Advanced settings; a private repo gives a private app; every push to `main` redeploys.
  OR-Tools Linux wheels can be checked in the PyPI metadata before deploying.
- `enumerate(items, start=1)`; `" + ".join(str(x) for x in items)` — work with the list itself, not its printed text.
- Correct output with misleading names is a time bomb: `used` held the remainder and the dict swapped the values back.
- Sanity checks in the UI: each row sums to the stock length; totals match the metrics (material balance).

**Next time (Fri 13.11 — stage 6)**
1. Cutting diagram: one horizontal strip per bar, parts as coloured segments, the remainder grey (Altair is already
   installed with Streamlit). Data prep first: segments with start/end positions per bar.
2. Saw kerf (cut width) in the algorithms, the model and the tests.
3. CSV export of the cutting plan (`st.download_button`).
4. Optional: group identical bars ("3 × 3200 + 1900"); app tests with `streamlit.testing.v1.AppTest` (good for a Wednesday).

---

## 2026-10-26 — Session 18: Streamlit app, steps 1–2 (logged on 12.11)

**Done**
- `app.py` (`6947236`): title and description, stock length input, parts table (`st.data_editor`, dynamic rows) built
  from `CONTROL_ORDER`, table rows → order dict, validation via `validate_order` with `st.error` + `st.stop()`.
  Checked: 7000 mm → "Part 7000 mm is bigger than stock length 6000 mm"; empty table → "Empty order";
  two rows of 1300 → quantities add up; empty cells are skipped.

**Learned**
- Streamlit reruns the whole script on every interaction; widgets return their current value.
- Positional arguments are a trap: `st.number_input('…', 1, 10000, …)` silently set `max_value=10000`
  (12 m bars are standard) — pass arguments by name.
- `st.data_editor` returns data in the type it received (list of dicts); empty cells come as `None` (`is None`).
- `while` repeats while the condition is true — with nothing changing inside it is an infinite loop; to skip an item
  use `if …: continue` (continue belongs to the nearest loop).
- A dict has keys, not `append`; `order["length"]` is the word "length", `order[length]` is the value of the variable;
  `dict.get(key, 0)` for accumulation. A leftover variable from an earlier loop silently gave a stale value.
- `try` / `except ValueError as e`: the message is built in one place (`validate_order`) — show `e` as is,
  don't wrap it in another template.
- The editor's auto-import struck again (`from unittest import skip`) — check `git diff` before committing.

---

## 2026-10-26 — Session 17: optimizer safeguards, solver-time experiment, stage 4 closed

**Done**
- `compare.py`: tuple unpacking in the summary loop, PEP 8 names (`4869212`).
- `optimal_cut`: guard "never return more bars than FFD" (`e2f814f`). It turned out to be redundant: with
  `m = len(ffd_bars)` the model has no columns for extra bars. Kept as insurance in case `m` is chosen differently later.
- `test_tiny_time_limit_not_worse_ffd`: at `time_limit=0.0001` the status is `UNKNOWN`, so the test exercises the
  FFD fallback; it checks bar count ≤ FFD and completeness of the same result. A broken fallback (`return []`)
  is now caught. 24 passed.
- Experiment (`experiment.py`, `docs/experiments.md`, `1cb1edb`): 4 orders (18–72 parts), symmetry breaking on/off,
  3 runs × 3 solves per variant, 30 s limit (never reached).
  - H1 (more parts ⇒ slower) — partially: 0.03 s → 0.26 s from 18 to 72 parts, but size is not the main factor.
  - H2 (`y[j] >= y[j+1]` ⇒ faster) — inconclusive: Big34 medians 7.9 s vs 7.6 s, ranges 5.2–14.1 vs 6.9–14.5 s overlap.
  - H3 (optimum > lower bound ⇒ slow) — confirmed: Big34 (13 vs 12) takes seconds; Big51/Big72 (optimum = LB) < 0.3 s.
- From now on, repository content is in English (`CLAUDE.md`, `dfb7100`).
- **Stage 4 closed on 26.10.**

**Learned**
- The most reliable safeguard is built into the design: choosing `m` from FFD already guarantees "not worse than FFD"
  (like a locating pin in a fixture instead of an inspection step after the operation).
- A test must check the result it actually produced — a second solver call checks a different result.
- Solve time is a measurement: units, a measuring range larger than the value (the time limit), repeated measurements,
  median and spread. If the ranges overlap, the difference may be noise.
- Symmetry: bars are interchangeable, so every plan has many equivalent numberings. `y[j] >= y[j+1]` removes only part
  of it, and CP-SAT detects symmetry on its own.
- What makes an order hard is the gap between the optimum and the lower bound, not the number of parts.
- English: articles (*the* optimum, *the* lower bound); no comma before *where* / *than*; decimal point, not comma.

**Next time (stage 5 — Streamlit)**
1. Split the code: algorithms and validation stay in `greedy.py` / `optimizer.py`, the UI goes into `app.py`.
2. Streamlit basics: the script reruns on every interaction; inputs (stock length, parts table via `st.data_editor`),
   a "Calculate" button, `st.metric` for bars / waste / savings vs. greedy.
3. Pilot "Hello world" deploy on Streamlit Community Cloud — needs a GitHub repository: decide what becomes the main hub
   (GitHub or the bundle sync).
4. Optional: apply the English corrections in `docs/experiments.md` if not done yet.

---

## 2026-10-23 — Сессия 16: честное сравнение методов (`compare.py`)

**Что сделали**
- `collect_parts` перенесена в `greedy.py` (одна копия вместо двух в тестах); заголовок таблицы — функция `print_header()`.
  Коммит `2c991b3`.
- `compare.py`: 4 метода (NF, FF, FFD, Optimal) + нижняя граница на 5 заказах, таблица по каждому и сводная:
  ```
  Order    Parts  NF  FF FFD Opt  LB
  Control     18  10  10   8   7   7
  A           17  10   9   8   7   7
  B           15   8   8   7   6   6
  C           14   7   7   6   5   5
  Small        3   3   2   2   2   2
  ```
  Оптимум везде равен нижней границе (заведомо лучший результат); FFD на «трудных» заказах проигрывает ровно одну трубу,
  отходы у него в 2.5–4 раза больше; на маленьком заказе FF и FFD оптимальны; NF — худший везде.
- Проверено: каждый алгоритм вызывается один раз на заказ (5 вызовов решателя на 5 заказов); `import compare` ничего не запускает.

**Что узнал**
- `git commit -m "..." -- файлы` — закоммитить только перечисленные файлы, даже если в индексе лежит что-то ещё.
- Результат считать один раз и сохранять в переменную: два вызова решателя могут дать разные равноценные решения,
  а все цифры отчёта должны относиться к одному «замеру».
- Данные хранить отдельно от оформления: в сводке — числа, формат — при печати (потом пригодится для README и Streamlit).
- Ручной счётчик рядом с циклом и параллельные списки — лишние источники правды; если нужен номер — `enumerate`.

**С чего начать в следующий раз**
1. Если не сделано: закоммитить `compare.py` (`git add` — в индексе пустая версия); мелочи — двойные кавычки снаружи
   f-строки в заголовке сводки, `for name, n_parts, nf, ff, ffd, opt, lb in summary:`, имена `nf_bars` и т. п.
2. Защита оптимизатора: если `FEASIBLE`, но труб больше, чем у FFD, — вернуть план FFD (или `add_hint` с планом FFD);
   тест: `optimal_cut(..., time_limit=0.0001)` даёт полный план не хуже FFD.
3. Этап 4 по ROADMAP почти закрыт: optimizer.py ✅, скрипт сравнения ✅, таблица ✅. Остаётся (по желанию)
   разобраться, почему модель тормозит на больших заказах (симметрия) — и закрыть этап. Дальше этап 5: Streamlit.

---

## 2026-10-22 — Сессия 15: оптимизатор на CP-SAT работает

**Что сделали**
- `optimizer.py` → `optimal_cut(parts, stock_length, time_limit=10)` — модель раскроя по шагам а–д:
  таблица `x[i][j]` (n × m) и `y[j]`; «каждая деталь в одной трубе» (`sum(x[i]) == 1`); «труба не переполнена»
  (накопление по столбцу ≤ `stock_length * y[j]`); `minimize(sum(y))`; лимит времени; сборка труб из решения
  (пустые отфильтрованы), запасной вариант — план FFD. m — по FFD.
- Результат: контрольный заказ — **7 труб, 3600 мм (8.6 %)** против 8 труб / 9600 мм у FFD; `{3500, 4000, 2500}` → 2;
  впритык `{3000: 2}` → 1. Проверено по 10 запусков на каждый заказ — 30/30.
- `test_optimizer.py`: 3 теста (маленький заказ, контрольный — количество и отходы, комплектность); 23 passed.
  Мутационная проверка оптимизатора: 5 из 5 дефектов пойманы. Коммиты `ba7905c`, `9c8f6be`.

**Что узнал**
- `x[i]` — строка детали (сумма строки — `sum(x[i])`); столбец трубы готовым не бывает — его собирают циклом по i.
- `x[i][j] == 1` — это требование модели, а не проверка; значение решения — `solver.value(x[i][j])`.
- Отладочный `print` с вписанным вручную индексом (`x[1][2]`) ломается на других данных — удалять после использования.
- `return` внутри цикла завершает функцию досрочно; если ни один `return` не сработал — функция вернёт `None`.
- Нельзя удалять элементы из списка, проходя по нему по индексам: всё сдвигается, счёт выходит за конец,
  соседние пустые проскакивают. Годные — перекладывать в новый список (или сразу не добавлять пустые).
- Решатель может давать разные равноценные решения от запуска к запуску — код и тесты не должны зависеть от того,
  какое именно получилось; в тесте проверять **один** результат одного вызова.
- Внутри функции не должно быть ЗАГЛАВНЫХ (глобальных) имён — всё через параметры.
- complexity ≠ completeness (сложность ≠ комплектность).

**С чего начать в следующий раз**
1. Скрипт сравнения (результат этапа 4): таблица NF / FF / FFD / Optimal + нижняя граница через `print_row`
   из `greedy` — на контрольном заказе и ещё 2–3 заказах, где жадные проигрывают.
2. `collect_parts` теперь в двух тестовых файлах — перенести в `greedy.py` (один источник правды).
3. Защита: если решатель вернул `FEASIBLE`, но труб больше, чем у FFD, — отдавать план FFD
   (или передать FFD решателю как стартовую подсказку `add_hint`).
4. По расписанию основной блок этапа 4 — 26.10.

---

## 2026-10-20 — Сессия 14: старт этапа 4, матрица переменных модели

**Что сделали**
- Проверено на черновике: модель раскроя на контрольном заказе решается за 0.09 с, `OPTIMAL`, 7 труб — скорость не проблема.
- Теория: формулы с Σ → код (таблица переменных `new_bool_var`, циклы с `model.add(sum(...))`, `minimize`,
  статус `OPTIMAL`/`FEASIBLE`, значения по умолчанию у параметров функции).
- Интерактивная схема: как два вложенных цикла строят таблицу `grid` (где создаётся `row`, где она попадает в `grid`).
- Начат `optimizer.py` — **черновик, не работает** (в индексе вместе с пустым `test.py`).
  Создание матрицы переменных пока даётся туго — следующий раз дробим на шаги мельче.

**Что узнал**
- Внутренний цикл проходит целиком на каждом шаге внешнего; `row = []` — внутри внешнего цикла (новая строка
  для каждого i), `grid.append(row)` — после внутреннего цикла.
- `grid[i][j]`: первый индекс — строка (деталь), второй — столбец (труба).
- `in (A, B)` — «равен одному из»; `FEASIBLE` — решение есть, оптимальность не доказана.

**С чего начать в следующий раз**
0. Убрать из индекса пустой `test.py`: `git restore --staged test.py`.
1. Разбор черновика `optimizer.py`:
   - `x` сейчас — плоский список; нужна таблица: строка на каждую деталь (как `row` в `grid`);
   - `flags_parts('')` — список вызывается как функция → `TypeError`; ограничению не хватает `== 1`, и суммировать нужно строку текущей детали;
   - `y` (трубы) ещё не созданы;
   - m из `first_fit(parts)` — это FF (10 труб); для FFD — `sorted(parts, reverse=True)` (8 труб, модель меньше);
   - импорты — в начало файла.
2. Мелкими шагами, с проверкой после каждого:
   а) только переменные: `x` (n × m) и `y` (m) → напечатать `len(x)`, `len(x[0])`, `len(y)` и `x[1][2]` (имя переменной);
   б) ограничение «каждая деталь в одной трубе»; в) ограничение «труба не переполнена»; г) цель и решение;
   д) результат → трубы. Эталоны: `{3500, 4000, 2500}` → 2 трубы; контрольный → 7 труб, 3600 мм.

---

## 2026-10-19 — Сессия 13: модель раскроя в общем виде, этап 3 закрыт

**Что сделали**
- `docs/cutting_model.md`, раздел «Общий вид» (`c8c5c46`): `x[i][j], y[j] ∈ {0, 1}`, i = 1..n, j = 1..m;
  для каждой детали i: `Σj x[i][j] = 1`; для каждой трубы j: `Σi l[i]·x[i][j] ≤ L·y[j]`; цель `min Σj y[j]`.
  Размер на контрольном заказе: m = 18 → 342 переменных, 36 ограничений; m = 8 (FFD) → 152 переменных, 26 ограничений.
  Описание FFD вынесено в раздел «Стартовое решение».
- `toy_model.py` (`3889ede`): всё, что читает решение, — внутри `if status == OPTIMAL` (проверено на невыполнимом спросе —
  печатается только `INFEASIBLE`); границы через `min()`; константы `MAX_FLANGES`, `GREEDY_PROFIT`.
- **Этап 3 закрыт 19.10** — на 4 дня раньше плана (ROADMAP, `294e709`).

**Что узнал**
- Индекс «для каждого» — тот, что меняется от строки к строке; индекс суммы — по чему складываем. Проверка — прочитать формулу словами.
- Ограничений типа «каждая деталь в одной трубе» — n (от m не зависит), типа «труба не переполнена» — m.
- `18^2` в Python = 16 (XOR); степень — `**`, в тексте — `18²` или `18 * 18`.

**С чего начать в следующий раз (этап 4)**
1. Как превратить формулы с Σ в код: переменные — список списков `x[i][j]` (`new_bool_var`), ограничения — циклы `for`
   с `sum(...)` внутри `model.add(...)`.
2. `optimizer.py`: функция, которая принимает детали и длину трубы и возвращает трубы с деталями (тот же формат, что у
   `first_fit`, — чтобы работали `remainders`, `print_row` и тесты комплектности). m — из FFD.
3. Эталоны: `{3500, 4000, 2500}` → 2 трубы; контрольный заказ → **7 труб, 3600 мм, 8.6 %** против 8 у FFD.
4. Необязательно: нормы и прибыль в `toy_model.py` — тоже в константы.

---

## 2026-10-16 — Сессия 12: модель раскроя в общем виде (черновик)

**Что сделали**
- Обе модели в `docs/` закоммичены (`f3073cd`).
- Начат раздел «Общий вид» в `docs/cutting_model.md` — **не закоммичен**, есть ошибки (см. ниже). Верно: данные n, m, l[i], L;
  ограничение «для каждой трубы j: Σᵢ l[i]·x[i][j] ≤ L·y[j]»; цель `min Σⱼ y[j]`; при m = 18 — 324 переменных x и 18 y.

**Что узнал**
- Σ — это «сложить по всем» (в Python — `sum(... for ...)`); «для каждого i» — одно ограничение на каждое значение индекса (в коде — цикл).
- Как найти «для каждого»: сравнить выписанные вручную строки — что меняется от строки к строке, то и индекс «для каждого»; по чему складываем — индекс суммы.
- `len(order)` у словаря-заказа = число типоразмеров (3), а не деталей (18): деталей — `sum(order.values())`.
- m можно взять из результата FFD: жадный алгоритм работает до построения модели, его решение уже известно.
- Модель описывает «что», а не «как». Жадное решение в переменных x, y — одна допустимая точка модели;
  его можно передать решателю как стартовую подсказку (`add_hint`).

**С чего начать в следующий раз**
1. Дочинить «Общий вид» в `docs/cutting_model.md`:
   - ограничение 1 — «для каждой **детали** i: Σⱼ x[i][j] = 1» (сейчас «для каждой трубы» — означало бы одну деталь на трубу);
   - `n = sum(order.values()) = 18`, а не `len(order)`;
   - m: оба варианта (m = n = 18 и m = FFD = 8), размер модели и число ограничений каждого типа;
   - диапазоны и значения переменных (`∈ {0, 1}`, i = 1..n, j = 1..m); одна система нумерации вместо `range(m)`;
   - раздел про FFD вынести отдельно как «Стартовое решение (FFD)». Закоммитить.
2. `toy_model.py`: расчёт загрузки — внутрь `if status == OPTIMAL`; `min()` для границ; константы `MAX_FLANGES`, `GREEDY_PROFIT`; `# `.
   После этого этап 3 закрыт.
3. Этап 4: `optimizer.py` — модель раскроя на CP-SAT; эталон `{3500, 4000, 2500}` → 2 трубы, контрольный заказ → 7 против 8 у FFD.

---

## 2026-10-16 — Сессия 11: первая модель в OR-Tools, модель раскроя на бумаге

**Что сделали**
- Автокоммит синхронизации `57b9e86` забрал незакоммиченное с прошлой сессии: `docs/toy_model.md` и строку нижней границы
  под столбцом `Bars`. В модели исправлено 2480 (`16a5236`).
- `toy_model.py` — первая модель на CP-SAT: a = 42, b = 16, 2480 €, оба станка 100 % (совпало с ручным расчётом);
  жадный план — 1850 €, прирост 630 €. Фонды станков — константы, границы переменных вычисляются из фондов.
- «Что, если» (`475d67b`): +10 ч фрезерного → 2620 €, +10 ч токарного → 2600 €; теневые цены 14 и 12 €/ч.
  Вывод модели противоречит интуиции жадного плана (там узким местом был токарный).
- `docs/cutting_model.md` — модель раскроя на примере `{3500, 4000, 2500}`, L = 6000, m = 3:
  `x[i][j]`, `y[j]` (0/1); `Σ_j x[i][j] = 1`; `Σ_i l_i·x[i][j] ≤ L·y[j]`; `min Σ y[j]`.
  Проверено решателем на черновой копии: OPTIMAL, 2 трубы — `[4000]`, `[3500, 2500]`. Не закоммичено.

**Что узнал**
- CP-SAT: модель → переменные с границами → `add` → `maximize/minimize` → `solve` → **проверить статус** → читать значения.
  Без проверки статуса при `INFEASIBLE` программа печатает «оптимум 0 €» — ложный результат.
- `model.add(2*a + b <= 100)` не сравнивает, а записывает требование в модель (как допуск на чертеже).
- Один стиль API (`snake_case`); старые имена (`NewIntVar`, `Solve`) тоже работают, но не смешивать.
- Теневая цена — ценность ещё одной единицы ресурса; верна только в некотором диапазоне.
- Модель раскроя: верхняя граница числа труб m — число деталей или результат жадного алгоритма (меньше модель — быстрее решатель).
  Переменных `x` — n × m (все возможные «переключатели»), а не только те, что станут единицами.
- Приёмы: сумма 0/1 = количество единиц; `число × переменная 0/1` = выключатель; `L·y[j]` справа связывает `y` с `x`.
- Входной контроль данных (`validate_order`) — не ограничение модели: ограничения связывают переменные решения.
- `^` в Python — XOR, не «и». В терминале появилась conda (`(base)`) — запускать только `.venv\Scripts\python.exe`.

**С чего начать в следующий раз**
1. Закоммитить `docs/toy_model.md` (в индексе) и `docs/cutting_model.md` (новый — нужен `git add`). Формулы — в блок кода.
2. `toy_model.py`: расчёт загрузки — внутрь `if status == OPTIMAL`; `min()` для границ; константы `MAX_FLANGES`, `GREEDY_PROFIT`; `# `.
3. Записать модель раскроя в общем виде (для n деталей и m труб, через Σ) — подготовка к коду.
4. Этап 4: `optimizer.py` — модель раскроя на CP-SAT для любого заказа; сначала эталон `{3500, 4000, 2500}` → 2 трубы,
   затем контрольный заказ → ожидаем 7 труб (8.6 % отходов) против 8 у FFD.

---

## 2026-10-12 — Сессия 10: этап 2 закрыт, первая оптимизационная модель на бумаге

**Что сделали**
- `print_row` принимает трубы и сам считает остатки; вывод отполирован (числа вправо, разные кавычки
  в f-строке заголовка, без лишнего `round`, PEP 8). Коммит `05c06ef`.
- Этап 2 закрыт: разделение на модули перенесено на этап 5, `dataclass` — на этап 6 по необходимости (ROADMAP, `1a8f49b`).
- Старт этапа 3 — теория: переменные решения, ограничения, целевая функция; целочисленная и линейная модель.
  Пример с коробками болтов: жадный «дешевле за штуку» — 36 €, оптимум — 31 €.
- Учебная модель (`docs/toy_model.md`, не закоммичено) — за три итерации:
  `max 40a + 50b`, `2a + b ≤ 100` (фрезерный), `a + 3b ≤ 90` (токарный), `b ≤ 25`, `a, b ≥ 0`, целые.
  Жадный план «сначала фланцы»: a = 15, b = 25 → 1850 €. Ручной оптимум: a = 42, b = 16 → 2480 € (оба станка загружены на 100 %).

**Что узнал**
- Модель описывает, **что** такое хорошее решение (как чертёж с допусками), а решатель находит, **как**; жадный алгоритм — рецепт.
- «ч на шт.» — норма времени, а не производительность: проверять размерность.
- Маршрут: каждое изделие проходит все операции → ограничение станка — сумма по всем изделиям («и», а не «или»).
- Проверка на здравый смысл: результат, требующий 585 ч при фонде 100 ч, — ошибка в постановке.
- Узкое место: жадный план упирается в токарный, фрезерный простаивает; оптимум — в «углу», где сходятся ограничения.
- Вспомогательные переменные (загрузка станков) — законный приём моделирования.

**С чего начать в следующий раз**
1. `docs/toy_model.md`: исправить 1680 + 800 = **2480**, опечатку `d1, d1` → `d1, d2`; закоммитить.
2. `toy_model.py` на OR-Tools (CP-SAT): целые переменные, ограничения, цель, решение. Эталон: a = 42, b = 16, 2480 €;
   сравнить с жадным 1850 €.
3. Мелочь: строку нижней границы — под столбец `Bars`, а не `Waste, %`.
4. Дальше — формулировка раскроя на бумаге: «деталь i режется из трубы j» (0/1), «труба j использована» (0/1).

---

## 2026-10-09 — Сессия 9: `next_fit` на трубах, тесты комплектности

**Что сделали**
- Первая сессия после настройки работы с двух машин. С ноутбука пришёл автокоммит `WIP: auto-sync` —
  в нём был только шаблон PyCharm `main.py`; удалён коммитом `d4214ce`. Git на ноутбуке настроен верно (приватный email).
- Тесты комплектности починены: детали собираются из каждой трубы (вспомогательная `collect_parts(bars)`)
  и сравниваются с заказом. Поверка: без `found = True` оба теста падают.
- `next_fit` возвращает трубы (смотрит только на `bars[-1]`); тесты и `main()` — через `remainders(...)`;
  новый `test_next_fit_keeps_all_parts`. 20 passed, таблица прежняя, `{3500, 4000, 2500}` → 3 трубы.
  Поверка: «впритык бракуется» и «деталь теряется» — оба дефекта пойманы.
- Работа по `next_fit` и тестам на конец сессии **не закоммичена** — закоммитить первым делом, если не успел.

**Что узнал**
- Автокоммит синхронизации `WIP: auto-sync` — смотреть, что в нём, в начале сессии. PyCharm: существующую папку
  открывать через File → Open, иначе он создаёт шаблон `main.py`.
- `git rm файл` — удалить файл и сразу записать удаление в индекс. Историю, которая уже ушла на другую машину,
  не переписывать — сломается синхронизация.
- `git commit -am` — добавить в индекс все изменённые отслеживаемые файлы и закоммитить.
- Вспомогательная функция в файле тестов (имя без `test_`) — pytest её не запускает; три копии кода → функция.
- `i` — по соглашению номер; для элемента списка — говорящее имя (`for bar in bars`).

**С чего начать в следующий раз**
1. Если не закоммичено — закоммитить работу по `next_fit` и тестам.
2. Шаг 2d: `print_row(title, bars, stock_length)` принимает трубы и сам считает остатки; `main()` без `remainders(...)`.
3. Закрыть этап 2: полировка таблицы (числа вправо, разные кавычки в f-строке заголовка), `reverse=True`.
   Решить, нужен ли `dataclass` сейчас или когда понадобится (визуализация, этап 6). По плану этап 3 — с 11.10.

---

## 2026-10-07 — Сессия 8: `first_fit` возвращает содержимое труб

**Что сделали**
- `first_fit` возвращает трубы с деталями: контрольный заказ → 10 труб, `[[1300, 1300, 1300, 1300], [1300, 1300, 1900], ...]`.
  Свободное место считается как `stock_length - sum(bars[i])` — один источник правды.
- Тесты и `main()` переведены на `remainders(...)`; эталонные числа не менялись. 17 passed, таблица прежняя. Коммит `08e5185`.
- Добавлены тесты `test_first_fit_keeps_all_parts` и `test_ffd_keeps_all_parts` (коммит `573c773`), 19 passed —
  но мутационная проверка показала, что они **ничего не проверяют** (см. ниже).

**Что узнал**
- 17 passed ≠ программа работает: `main()` и `print_row` тестами не покрыты — поэтому в приёмке два пункта
  (тесты + прежняя таблица). Как ОТК по деталям без контрольной сборки узла.
- Имя переменной должно соответствовать содержимому (`remaining = len(...)` — не остатки, а количество).
- `extend` добавляет элементы по одному, `append` — список целиком одним элементом.
- Комплектность сверяют по отсортированным спискам: важен состав, а не порядок.
- Тест, который сравнивает результат сам с собой, всегда проходит; поверка (сломать код → тест должен упасть) это выявляет.

**С чего начать в следующий раз**
1. Починить тесты комплектности: собирать **детали** из каждой трубы (`extend` в цикле по `bars`) и сравнивать
   с **заказом** — `sorted(assembled) == sorted(parts)`. Поверка: удалить `found = True` → оба теста должны упасть → вернуть.
2. Мелочь: в тестах баланса `sum(remainders(bars, 6000))` → `sum(remaining)`.
3. Шаг 2c: `next_fit` на трубах (последняя труба — `bars[-1]`) + тесты на `remainders(...)` + тест комплектности.
   Шаг 2d: `print_row` принимает трубы сам.

---

## 2026-10-02 — Сессия 7: `match=` в тестах, начало перехода на «содержимое труб»

**Что сделали**
- Во все тесты проверки ввода добавлен `match=` — тест проверяет не только «брак», но и причину.
  Мутационная проверка `validate_order`: 5 из 5 дефектов пойманы. Коммит `26721ae`.
- Начат рефакторинг: алгоритмы должны возвращать **трубы с деталями** (`[[1300, 1300, ...], [3200], ...]`),
  а не только остатки. Готово: `remainders(bars, stock_length)` + тест. В работе: `first_fit` — **не закоммичено**,
  6 тестов падают.

**Что узнал**
- `pytest.raises(..., match="...")` ищет текст в сообщении; маркировка должна быть уникальной для проверки.
- Два параллельных списка (`bars` и `remaining`) — два источника правды: забыл обновить один → рассинхрон и `IndexError`.
  Лучше один источник: свободное место считать как `stock_length - sum(bars[j])`. Сначала правильность, оптимизация потом.
- Список не растёт от обращения по номеру — ни `bars[j].append(...)`, ни `bars[j] = []` для несуществующей ячейки.
  Новый элемент — только через `append` у самого списка: `bars.append([part])` = новая труба с деталью.
- `append` работает с тем списком, у которого вызван: `bars[j].append` — в трубу, `bars.append` — на стеллаж.
- Схема «один индекс `j`, при переполнении `j + 1`» — это next-fit, а не first-fit.
- `git --no-pager show HEAD:greedy.py` — посмотреть файл из последнего коммита, не трогая текущий.

**С чего начать в следующий раз**
1. Дочинить `first_fit`: `for i in len(bars)` → `range(len(bars))`; вернуть `found = True` перед `break`
   (без него деталь задваивается: `[3000, 3000]` → `[[3000, 3000], [3000]]`); убрать лишний `j = 0`.
   Проверка: контрольный заказ → 10 труб, первая `[1300, 1300, 1300, 1300]`, шесть по `[3200]`.
2. Перевести остальные тесты с `first_fit` на `remainders(...)`; в `main()` передавать в `print_row` остатки. 17 passed → коммит.
3. Шаг 2c: `next_fit` на трубах (идея с последней трубой — `bars[-1]`). Шаг 2d: `print_row` принимает трубы.
   Шаг 2e: тест «ни одна деталь не потерялась и не задвоилась» для трёх методов.

---

## 2026-10-01 — Сессия 6: входной контроль заказа (`validate_order`)

**Что сделали**
- Ошибка сборки тестов: редактор сам вставил импорт `from jsonschema.benchmarks.const_vs_enum import value` — удалён.
- `validate_order(order, stock_length)`: `raise ValueError` с сообщениями, в которых есть значения
  (`Part 7000 mm is bigger than stock length 6000 mm`). Проверки всего заказа — до цикла, позиций — внутри.
  Деталь, равная трубе, допустима. `main()` вызывает проверку первой строкой (бесконечный `while` убран).
- 6 тестов на проверку ввода, всего 16 passed. Нулевые границы добавлены после мутационной проверки.
- Коммиты: `19995fb`, `b44e0df`.
- Мутационная проверка `validate_order`: 4 из 5 дефектов пойманы. Не пойман `stock_length <= 0` → `< 0`:
  при трубе 0 любая деталь «длиннее трубы», и `ValueError` выбрасывает **другая** проверка — тест проходит по чужой причине.

**Что узнал**
- Автоимпорт редактора вставляет чужие импорты — перед коммитом смотреть `git diff`.
- Словарь нельзя сравнить с числом (`TypeError`). Цикл `while`, в котором не меняется условие, — бесконечный.
- `raise` лучше `True/False`: сообщение говорит, что и где не так, и ошибку нельзя молча проигнорировать.
- Граничное значение (0) проверять отдельно; имя теста должно совпадать с тем, что он проверяет.
- `pytest.raises(ValueError)` ловит **любую** `ValueError` — не знает, какая проверка сработала (маскировка).
- `less` (листалка git): `q` — выход, `s` — сохранить в файл; `git --no-pager diff` — без листалки.

**С чего начать в следующий раз**
1. Тест трубы ≤ 0: проверять текст сообщения — `pytest.raises(ValueError, match="Stock length")`;
   повторить мутационную проверку — дефект `<= 0` → `< 0` должен ловиться. Подумать о `match=` для всех тестов проверки ввода.
2. Этап 2 дальше: представление результата с **содержимым** каждой трубы (какие детали в ней), а не только остатки —
   понадобится для визуализации; `dataclass`; разделение на модули (данные / алгоритмы / вывод).
3. Мелочи: `a` в тесте нижней границы, в тестах баланса считать алгоритм один раз, полировка таблицы.

---

## 2026-09-30 — Сессия 5: тесты доведены, старт проверки входных данных (прервана)

**Что сделали**
- `test_greedy.py` переписан по AAA, `CONTROL_ORDER` вынесен в константу; исправлены тест NF ≠ FF
  (заказ `{3500: 1, 4000: 1, 2500: 1}`, сравнение количества труб) и «вечно годный» тест FFD. 10 passed, коммит `cebfad9`.
- Мутационная проверка набора тестов: 5 намеренных дефектов в копиях `greedy.py` — все пойманы.
- Решено, как обрабатывать брак на входе: отдельная функция `validate_order(order, stock_length)`
  («входной контроль»), `raise ValueError` с понятным сообщением. Брак: деталь длиннее трубы
  (равна — годна), пустой заказ, длина или количество ≤ 0, длина трубы ≤ 0.
- Начата реализация `validate_order` и тестов к ней — **не закоммичено**, на момент остановки
  `test_greedy.py` падает на этапе сборки (collection error).

**Что узнал**
- Мутационное тестирование — поверка набора тестов: вносим дефект, тесты должны упасть.
- Разные наборы данных ловят разные дефекты (отсутствие `break` поймали только тесты FFD).
- Инвариант проверяет внутреннюю согласованность, но не заменяет сверку с эталоном
  (лишняя деталь в `expand_order` прошла тесты баланса).
- Исключения: `raise ValueError(...)` — аварийная остановка с сообщением; `with pytest.raises(ValueError):` — тест, что брак не проскочит.
- TDD: заглушка → тест (красный) → реализация (зелёный).

**С чего начать в следующий раз**
1. Запустить `python -m pytest -v` и разобраться с collection error (чаще всего — импорт или синтаксис).
2. Доделать `validate_order` по TDD: `{7000: 1}` → ошибка, `{6000: 1}` → без ошибки (граница), `{}` → ошибка;
   затем длина ≤ 0, количество ≤ 0, труба ≤ 0. Вызвать в начале `main()`.
3. Мелочи в тестах: удалить `from platform import AndroidVer` (возвращается автодополнением?),
   `a/b/c` → `bars/parts_total/waste`, в тестах баланса считать `first_fit` один раз.
4. Все зелёные → коммит.

---

## 2026-09-29 — Сессия 4: старт этапа 2 — `main()`, pytest, первые тесты

**Что сделали**
- `greedy.py`: исполняемая часть перенесена в `main()` + `if __name__ == "__main__":` —
  `import greedy` больше не печатает таблицу.
- Установлен pytest 9.1.1. Зависимости для разработки — в отдельном `requirements-dev.txt`
  (`-r requirements.txt` + pytest); `.pytest_cache/` в `.gitignore`.
- Начат `test_greedy.py` (не закоммичен): 10 тестов — разворот заказа, контрольный пример,
  «впритык», нижняя граница, баланс металла для трёх методов. 9 проходят, но:
  `test_next_fit_differs_from_first_fit` падает, а `test_ffd_control_example` проходит **всегда** (ложная годность).

**Что узнал**
- `__name__`: при прямом запуске — `"__main__"`, при импорте — имя модуля. Шаблон `main()` + проверка.
- Зависимости приложения и зависимости разработки — в разных файлах (штангенциркуль не едет к заказчику).
- pytest: файлы `test_*.py`, функции `test_*`, `assert`, запуск `python -m pytest -v`.
  Отчёт при падении читать по цепочке `where` снизу вверх.
- Ловушка `assert (x), y == z` — это `assert условие, сообщение`: проверяется только `x`.
  Тест, который не может упасть, хуже отсутствия теста → **поверка теста**: один раз сломать ожидаемое
  значение и убедиться, что тест упал.
- Структура теста AAA (подготовка → вызов → проверка), промежуточные переменные, один `assert` на требование.
- Регрессионный тест — на каждый найденный дефект. Инвариант — свойство, верное для любого входа
  (куплено = детали + отходы).
- Тест должен различать то, что проверяет: на контрольном примере NF и FF совпадают — нужен другой заказ.
- Коммит — только законченный работающий шаг; незаконченное спокойно лежит на диске.

**С чего начать в следующий раз**
1. Доделать `test_greedy.py`:
   - `test_next_fit_differs_from_first_fit` — заказ `{3500: 1, 4000: 1, 2500: 1}`, сравнивать **количество** труб (NF 3, FF 2), два `assert`;
   - `test_ffd_control_example` — починить скобки (строка 21);
   - переписать тесты по AAA, `CONTROL_ORDER` константой в начале файла, убрать `from platform import AndroidVer`, объединить импорты;
   - поверка: сломать ожидаемое значение в тесте FFD → должен упасть → вернуть.
   Все зелёные → коммит.
2. Проверка входных данных: пустой заказ, деталь длиннее трубы. Сначала решить, как программа
   должна себя вести, потом тест, потом код.
3. Необязательная полировка таблицы (числа вправо, кавычки в f-строке, PEP 8).

---

## 2026-09-28 — Сессия 3: функции, сравнение алгоритмов — этап 1 закрыт

**Что сделали**
- Код разложен на функции: `expand_order`, `first_fit`, `next_fit`, `lower_bound`, `print_row`.
- Next-fit вернулся (смотрит только на `remaining[-1]`, условие через ленивый `or`).
  FFD — без новой функции: `first_fit(sorted(parts, reverse=True), ...)`.
- Таблица сравнения на контрольном примере: NF 10 / 36.0%, FF 10 / 36.0%, FFD 8 / 20.0%, нижняя граница 7.
- Найдены и исправлены ошибки: `expand_order` брал глобальный `ORDER` вместо параметра;
  `print_row` брал глобальный `STOCK_LENGTH`; в `next_fit` граница `>=` вместо `>` (деталь «впритык» открывала новую трубу).
- Коммиты: `9ba8e03`, `d931a6e`, `d06fc20`, `73023f6`, `97e68b3`.

**Что узнал**
- Функции: `def`, параметры, `return` ≠ `print`, переменные внутри функции — локальные.
  Всё, что функция использует, передавать параметром. `order` и `ORDER` — разные переменные.
- Аргументы вычисляются до вызова: в `print_row` приходит список остатков, а не функция.
- Пустой список в условии — «ложь»; `and` / `or` ленивые — правая часть не вычисляется, если результат уже ясен.
- `sorted()` возвращает новый список, `.sort()` меняет исходный и возвращает `None`.
- Граничные условия (`>` или `>=`) — как границы поля допуска. Их ловят только тесты «впритык»;
  совпадение с эталоном на одном примере ошибку не показало.
- f-строки: выравнивание `<` / `>`, ширина, `.1f`. Одинаковые кавычки внутри f-строки работают только с Python 3.12.
- PowerShell: `>>` — не закрыта кавычка или скобка; выход — Ctrl+C.
- Сообщение коммита должно совпадать с содержимым; короткий заголовок + подробности во втором `-m`.

**С чего начать в следующий раз**
1. Необязательная полировка: числа в таблице — по правому краю (`>`), разные кавычки в f-строке заголовка,
   `reverse=True` без пробелов, `# ` в комментариях (PEP 8).
2. **Этап 2.** Первый шаг — `if __name__ == "__main__":` (сейчас `import greedy` выполняет весь файл,
   а тесты будут импортировать модуль). Затем pytest (спросить разрешение на установку) и первые тесты:
   контрольный пример, «впритык», NF ≠ FF, пустой заказ, деталь длиннее трубы.
3. Держать в уме: для визуализации понадобится знать, **какие детали** лежат в каждой трубе,
   а не только остатки — представление данных поменяем на этапе 2 (dataclass).

---

## 2026-09-27 — Сессия 2: first-fit работает, первые свои коммиты

**Что сделали**
- Написан first-fit на **списке остатков** (`remaining`): все начатые трубы в одном списке — своя идея,
  выросла из попытки переделать next-fit.
- Проверка на 6 наборах: контрольный пример 10 / 21600 / 36.0% ✅, `{3500: 1, 4000: 1, 2500: 1}` → 2 ✅,
  два случая «впритык» ✅. Не обработаны (задача этапа 2): пустой заказ → `ZeroDivisionError`,
  деталь длиннее трубы → отход −1000 мм.
- Чистка кода без изменения результата: удалён мёртвый код, `sum()`, имена `ORDER` / `parts` / `remaining` / `found`,
  `for part in parts`, вывод через f-строку.
- Первые самостоятельные коммиты: `313abbd` (first-fit), `84c91da` (чистка).
- Next-fit из файла удалён — вернётся на шаге с функциями.

**Что узнал**
- Блок после `:` не может быть пустым → `IndentationError`; заглушка — `pass`.
- Два алгоритма в одном цикле мешают друг другу (заглядывание вперёд, двойной учёт отходов).
- `bool` (`True` / `False`) для флагов. `for x in lst` даёт копию значения — чтобы **изменить** элемент, нужен индекс.
- Рефакторинг: код понятнее, результат тот же. Сначала коммит годной версии, потом улучшения.
- `git commit` забирает всё из индекса — перед коммитом смотреть `git status`. Статус `AM` = в индексе одна версия, на диске другая.
- Неправильное число хуже падения: отход −1000 мм выглядит как результат.
- f-строки (`f"{x:.1f}"`), PEP 8 — «ГОСТ» оформления Python-кода.

**С чего начать в следующий раз**
1. Мелочь: во внутреннем цикле `_` используется как индекс (`remaining[_]`) — переименовать в `j`
   (`_` — только для переменных, которые не нужны).
2. **Функции:** `first_fit(parts)` → возвращает список остатков; `next_fit(parts)` (смотрит только на `remaining[-1]`);
   нижняя граница `ceil(sum(parts) / STOCK_LENGTH)`; FFD = `first_fit(sorted(parts, reverse=True))`.
3. Вывод — таблица сравнения. Эталон: NF 10 / 36.0%, FF 10 / 36.0%, FFD 8 / 20.0%, нижняя граница 7.
   Этап 1 — до 29.09.

---

## 2026-09-26 — Сессия 1: настройка проекта, первый жадный алгоритм

**Что сделали**
- Проверили окружение: Python 3.14.7, git 2.55. OR-Tools 9.15 и Streamlit 1.64 есть под Python 3.14.
- Настроили git: имя и приватный noreply-email GitHub (аккаунт `maxpodrez-ai`).
- Создали проект: `.venv`, `requirements.txt` (версии зафиксированы), `.gitignore`, `README.md` (EN),
  `CLAUDE.md`, `ROADMAP.md` (8 этапов). Личное расписание вынесено в `SCHEDULE.local.md` — вне git.
- Подобрали контрольный пример на весь проект: заготовка 6000 мм, `{1300: 6, 1900: 6, 3200: 6}`.
  Эталон: first-fit 10 заготовок / 36.0%, FFD 8 / 20.0%, оптимум 7 / 8.6%, нижняя граница 7.
- Начат `greedy.py`: разворот словаря в плоский список работает. Получился next-fit вместо first-fit;
  пока падает с ошибкой, не закоммичен.

**Что узнал**
- venv — отдельная «кладовая» библиотек для проекта. pip сам разворачивает дерево зависимостей
  (заказали 2 пакета — приехало 40). Wheel `cp314-win_amd64` собран под конкретный Python и ОС.
- git: `init` / `add` / `commit`, `.gitignore`. История хранит всё навсегда — личное сразу держать вне git.
- Словарь ≠ список: доступ по ключу (`PARTS[1300]`), а не по номеру. `.items()` отдаёт кортежи
  `(1300, 6)`, распаковка `length, count = pair`.
- Индексы с нуля: у списка из 18 элементов последний — `x[17]` или `x[-1]`; `x[18]` → `IndexError`.
- Next-fit смотрит только на текущую трубу, first-fit — на все начатые. Совпадение с эталоном
  на одном примере не доказывает, что алгоритм правильный (на `{3500: 1, 4000: 1, 2500: 1}`: NF = 3, FF = 2).
- % отходов считаем от купленного металла (n × 6000), это 1 − КИМ.

**С чего начать в следующий раз**
1. Доделать next-fit в `greedy.py`: индекс в строке 30 (`bars[-1]`); блок после цикла (двойной учёт,
   `current` или `remainder`?); % отходов от `n × 6000`; переименовать список деталей `bars` → `parts`.
   Цель: 10 / 21600 мм / 36.0%. Закоммитить самостоятельно.
2. Написать first-fit на списке списков. Проверить: контрольный пример (10 / 36.0%)
   и `{3500: 1, 4000: 1, 2500: 1}` (должно быть 2 заготовки).
3. Нижняя граница (`math.ceil`), бонус — FFD (8 / 20.0%). Этап 1 — до 29.09.
