"""Postmark — Dapr 1.19 implementation of Advent of Workflow, challenge 1."""
from argparse import ArgumentParser
from pathlib import Path
import json
import re
import uuid
from dapr.ext.workflow import WorkflowRuntime, DaprWorkflowClient

CATALOGUE = (("bicycle", "BIK"), ("chemistry set", "CHM"), ("kite", "KIT"), ("puppy", "PUP"))
SCORES = {"Ada": 92, "Bo": 50, "Cy": 31}
LETTER = {
    "letterId": "L-0042",
    "child": "Ada",
    "text": "Dear Santa, I would like a Bicycle, a Chemistry Set and a puppy. Love, Ada",
}
runtime = WorkflowRuntime()


@runtime.activity
def extract_wishes(ctx, letter):
    if not re.fullmatch(r"L-[0-9]+", letter["letterId"]):
        raise ValueError("Use the form L-0042.")
    text = letter["text"].casefold()
    codes = [code for term, code in CATALOGUE if term in text]
    if not codes:
        raise ValueError("No catalogue item found.")
    return {"child": letter["child"], "letterId": letter["letterId"], "wishes": codes}


@runtime.activity
def check_nice_list(ctx, found):
    if found["child"] not in SCORES:
        raise ValueError("No score on file.")
    return {**found, "niceScore": SCORES[found["child"]]}


@runtime.activity
def assign_gift(ctx, scored):
    prefix = f"GIFT-{scored['wishes'][0]}" if scored["niceScore"] >= 70 else "COAL"
    return {**scored, "giftCode": f"{prefix}-{scored['letterId'][2:]}"}


@runtime.workflow
def postmark(ctx, letter):
    found = yield ctx.call_activity(extract_wishes, input=letter)
    scored = yield ctx.call_activity(check_nice_list, input=found)
    return (yield ctx.call_activity(assign_gift, input=scored))


def run(letter):
    client = DaprWorkflowClient()
    instance = client.schedule_new_workflow(
        postmark, input=letter, instance_id=f"postmark-{letter['letterId']}-{uuid.uuid4().hex[:8]}"
    )
    state = client.wait_for_workflow_completion(instance, timeout_in_seconds=55)
    if state is None or state.failure_details or not state.serialized_output:
        raise RuntimeError(f"{instance} failed or timed out: {state and state.failure_details}")
    return {
        "instance": state.instance_id,
        "workflow": state.name,
        "started": state.created_at.isoformat(),
        "completed": state.last_updated_at.isoformat(),
        "status": state.runtime_status.name,
        "input": json.loads(state.serialized_input),
        "output": json.loads(state.serialized_output)
    }


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--record", type=Path, help="Write full receipt to a new JSON file")
    parser.add_argument("--letter", type=Path, help="Supply a different sample as UTF-8 JSON")
    args = parser.parse_args()
    message = json.loads(args.letter.read_text(encoding="utf-8")) if args.letter else LETTER
    runtime.start()
    try:
        result = run(message)
        print(result["instance"])
        print(json.dumps(result["output"], indent=2))
        if args.record:
            with args.record.open("x", encoding="utf-8") as receipt:
                json.dump(result, receipt, indent=2)
                receipt.write("\n")
    finally:
        runtime.shutdown()
