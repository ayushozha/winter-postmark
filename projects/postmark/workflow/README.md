# Postmark

[Challenge 1, The Pneumatic Letter Tube](https://github.com/diagrid-labs/advent-of-workflow/issues/8) · Dapr OSS

The orchestrator in `postmark.py` schedules three activities in series. The reader strips out the letter text, keeping the child, letter ID and matched codes in catalogue order. The second activity carries that bundle forward with one score. The final activity needs only the scored bundle to decide which label to print.

## Run it locally

Use Python 3.12, Dapr 1.19 or newer and a Dapr actor-capable state store. With Docker running, install the [Dapr CLI](https://docs.dapr.io/getting-started/install-dapr-cli/) and run `dapr init` once if you have not already initialized Dapr. In an activated Python virtual environment in this directory, run

```sh
python -m pip install -r requirements.txt
python -m unittest -v
dapr run --app-id postmark -- python postmark.py --record receipt.json
```

A receipt needs a fresh filename. To keep the sidecar up while inspecting the run, start it separately with `dapr run --app-id postmark --dapr-http-port 3500 --dapr-grpc-port 50001` in one terminal, then run `python postmark.py --record receipt.json` in the virtual environment in another. Use the same two ports in DAPR_HTTP_PORT and DAPR_GRPC_PORT if you change them. Open the local Dapr Dev Dashboard, select Workflows, and choose the printed instance ID. Inspect the three scheduled and completed pairs in Event History.

With `--letter sample.json` you can supply another fictional letter with the same three keys. Try listing a puppy before a kite. The kite comes first in the catalogue. Changing Ada to Bo reduces the score to 50 and routes the letter to coal. Inputs with no catalogue match, absent scores or invalid letter IDs are deliberately rejected instead of inventing a gift.

## Evidence

The [unmodified dashboard screenshot](event-history.png) and [workflow receipt](recorded.json) come from a local Python 3.12 run on Dapr 1.19.3 and SDK 1.19.1. The event history contains one schedule and completion pair per activity. The output preserves the zeroes in the ticket number.

## Credits

The fictional input, rules and setting come from the linked Diagrid brief. Ayush requested the entry and used OpenAI Codex to design, implement, test and run it. The workflow runs entirely on open source Dapr. No Diagrid bonus run is claimed.
