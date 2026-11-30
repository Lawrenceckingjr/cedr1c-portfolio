# Scope Sheet Builder: a browser tool that writes down what is included

The Scope Sheet Builder turns a few answers into a plain-language project scope: goal, deliverables, exclusions, timeline, revision rounds, a payment schedule that adds up to the cent, and hand-off terms. It is live and free to try at [cedr1c.app/scope-builder](https://cedr1c.app/scope-builder).

*Independent project, built with the human-directed, AI-assisted method described in [how this work was built](../../README.md#how-this-work-was-built).*

## The problem

Most small projects go wrong because the scope was vague: nobody wrote down what is included, what is not, how many changes are covered, or when payments are due.

## What I built

One page of plain HTML and JavaScript: no framework, no accounts, no build step for the visitor. It runs entirely in the browser, and nothing you type is sent anywhere, stored or tracked. The site's content-security policy allows scripts and styles from its own origin only.

## Results

**12 checks** pass, covering rounding (payment amounts always add up to the cent, with any remainder absorbed by the last payment), bad dates, bad prices, empty input, the revision limit and fallback behaviour for unknown choices.

## What went wrong, and what I did about it

Money rounding is the classic place for a tool like this to be quietly wrong: splitting an amount into 30/40/30 can leave the parts a cent short or over. I wrote a check that tries awkward totals (a single cent, 99.99, 3,333.33) across both payment schedules and requires the parts to sum exactly, then confirmed the check can fail by running it against a deliberately broken version of the rounding code. It failed, as it should. The fix is to let the last payment absorb the remainder.

## What this does not show

The checks cover the tool's logic, not accessibility audits across devices or behaviour under unusual browsers.
