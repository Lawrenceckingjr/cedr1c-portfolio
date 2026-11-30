# How I work: engineering practices

These are the habits behind the numbers. They are short on purpose.

1. **Fix the bar before the test.** Acceptance criteria and thresholds are written, and their hash recorded, before any repair. They may be tightened later, never weakened after a failure.
2. **Checks must be able to fail.** Qualification gates include negative controls demonstrated to detect deliberately introduced faults: a deliberately broken input or a deliberately broken implementation that the gate must catch. A check that has never been seen to fail proves little.
3. **Tie evidence to the code that produced it.** Results record a hash of the product they tested. If the code changes, the result is stale and is rejected until the check is run again.
4. **Bound the repair effort.** At most two repair cycles per failing check, then I report what remains. Failed passes are archived, not overwritten.
5. **Use honest states.** PASS, FAIL, NOT RUN, BLOCKED, NOT APPLICABLE. A missing result is never a pass, and a skipped check is reported as skipped.
6. **Keep the kinds of evidence apart.** Synthetic versus real data, mock versus real services, a single run versus a repeated one, measured versus estimated. Each figure says which it is.
7. **Say what was not measured.** Limits and open questions are written next to the results, not in an appendix.
8. **Check before sharing.** Secret scans on the working tree and the history, a review of every file that leaves the machine, and an explicit allowlist.
9. **Work with an AI assistant, with a human on the acceptance criteria.** The assistant writes much of the code; I decide what "done" means, review the output, run the checks, and use an independent second review on milestones where the cost of being wrong is high.
