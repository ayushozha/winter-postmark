# Postmark · The Pneumatic Letter Tube

[Try it live](https://winterlabs.srv1165436.hstgr.cloud/postmark/) · [Watch the 58-second demo](https://winterlabs.srv1165436.hstgr.cloud/postmark/watch.html) · [Source and tests](https://github.com/ayushozha/winter-labs-2026/tree/main/projects/postmark)

A letter jams on its way to a sorting desk. The reader remembers the wishes, but can anyone tell whether they were scored or assigned a gift? Postmark shows each handoff in a durable workflow.

1. A reader checks the letter against an ordered catalogue. Repeated words count once. The first match follows catalogue order.
2. The next activity receives those codes, looks up the sender and appends one score.
3. The final activity uses the passed score and codes to print a label. It treats the letter number as text, so its leading zeroes survive.

## Inspect the result

The saved run is a real Dapr OSS execution. Open **View event history** to inspect the unmodified dashboard image. The 12 events include three sequential schedule and completion pairs. Download the workflow receipt to compare input and output with [the event fork](https://github.com/ayushozha/advent-of-workflow/tree/main/challenge-01).

**Try a letter** is a local simulation using the same fictional catalogue and scores. Put a puppy before a bicycle in Ada's letter. The bicycle still wins. Switch to Bo and sort the same wishes. His 50 falls below the 70 threshold, so the ticket changes to `COAL-0042`. Return to **Saved run** to see Ada's untouched receipt. Simulation downloads carry a separate status.

The staging site serves a replay and a browser simulator. It never sends letters to a server. Run the actual workflow locally with the steps in [the workflow guide](workflow/README.md). The three-child table and rules are fictional fixtures for a programming challenge.

## How the project was made

The fictional letter, catalogue, scoring rules and setting come from [Diagrid's challenge brief](https://github.com/diagrid-labs/advent-of-workflow/issues/8). Ayush requested this entry. OpenAI Codex implemented and tested the workflow and viewer, executed the local Dapr run and directed the film. ImageGen supplied a design study. The stamp and conveyor were drawn in code. Motion Studio combines the conveyor animation with browser captures and OpenAI Sound narration.

## Reproduce it

The Python workflow uses Dapr 1.19.3, SDK 1.19.1 and an actor-capable Redis state store. Six tests exercise the original input, order, duplicates, score boundaries, invalid mail and chained activity inputs. Run them with `python -m unittest discover -s projects/postmark/workflow` after installing workflow/requirements.txt.

From the repository root, run `npm run build`, `node --test projects/postmark/*.test.mjs`, then `python test/flows.py postmark` with the repository browser prerequisites. The JavaScript tests compare the real result against the simulator and check every combination of known sender and nonempty wish set. The event history is saved at [full resolution](assets/event-history.png).
