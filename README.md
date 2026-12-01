# SlotProof

Can I attend a session and still make my next commitment?

SlotProof is a Strands Agents CLI with Amazon Nova Lite on Amazon Bedrock. The agent reads a natural-language request and invokes a Python scheduling tool. The tool checks both legs of the walk, ranks feasible sessions by their smallest schedule margin, and produces an audit table with signed minutes. The CLI renders the decision from the tool result.

The included agenda and travel estimates are fictional. The tool accepts same-day times, the topics agents and ml, and the sample venues Forum and Expo.

## Run

Use Python 3.10 or later and an AWS identity with Amazon Bedrock invocation access. The default is the US Nova Lite inference profile, called from us-east-1. Set BEDROCK_REGION and BEDROCK_MODEL_ID if your account uses a different supported configuration.

```sh
python -m pip install -r requirements.txt
python slotproof.py --check
python slotproof.py --demo fit
python slotproof.py --demo tight
python slotproof.py --ask "Find an ML session. I am free at 16:00 at Forum and need to reach Expo by 17:00."
```

The first demo should select A2 and leave eight minutes before the Expo commitment. The second moves that commitment 15 minutes earlier and should report that no session fits. Negative margins tell you which constraint eliminated each candidate.
