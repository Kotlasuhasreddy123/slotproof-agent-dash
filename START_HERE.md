# SlotProof in 15 minutes

Event cutoff from your listing is 5:00 PM PST on November 30. Use the earlier of the cutoff and the minutes below. Read the event's Rules tab for any restrictions on starter code or AI assistance before using this package. Make one in-scope contribution yourself if the rules permit starter code. For example, set the walking time for both directions in WALK, based on a route you measured, and verify the two scenarios remain distinct. The supplied demos and copy assume the original 12-minute value. If you change it, update the self-check expectations, demo claims, and captions wherever affected.

## Minutes 0–5 | Get a real AWS run

**If your laptop already has working AWS credentials**, open PowerShell inside the extracted SlotProof folder. Use a configured profile if needed, for example `$env:AWS_PROFILE = 'my-profile'`. For an existing IAM Identity Center profile, refresh it with `aws sso login --profile my-profile`. Then run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe slotproof.py --check
.\.venv\Scripts\python.exe slotproof.py --demo fit
.\.venv\Scripts\python.exe slotproof.py --demo tight
```

**If you don't have laptop credentials**, sign in to your own AWS Console, choose US East (N. Virginia), and launch CloudShell from the top toolbar. In CloudShell, choose **Actions → Upload file**, and upload the downloaded `SlotProof.zip` directly. Run:

```bash
unzip -o SlotProof.zip
cd SlotProof
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python slotproof.py --check
.venv/bin/python slotproof.py --demo fit
.venv/bin/python slotproof.py --demo tight
```

If Bedrock says credentials are missing or expired, use CloudShell with an active AWS Console session or refresh your intended AWS profile. If the call returns AccessDenied, switch to an existing role permitted to invoke the Nova Lite profile and its destination models, or ask the on-site AWS staff for help. Strands streams by default and may need bedrock:InvokeModelWithResponseStream as well as bedrock:InvokeModel. If the error is specifically about cross-Region inference and your account allows in-Region inference, try `amazon.nova-lite-v1:0` with `BEDROCK_REGION=us-east-1`. In PowerShell use `$env:BEDROCK_MODEL_ID = 'amazon.nova-lite-v1:0'`. In CloudShell use `export BEDROCK_MODEL_ID=amazon.nova-lite-v1:0`. The --check command verifies Python scheduling logic only. Use successful live model runs for submission screenshots.

## Minutes 5–8 | Capture two screenshots

Run the fit demo in a clean terminal. Use **Win + Shift + S** and capture the title, input, decision, and audit table. Save as `01-session-fits.png`. Repeat with the tight demo and save `02-no-session-fits.png`. On default data the first run selects A2 with +8 minutes of exit margin. The second shows A2 misses the commitment by 7 minutes. Keep AWS identities, account IDs and credentials outside the crop.

## Minutes 8–11 | Make the source visible

1. Open [GitHub new repository](https://github.com/new), choose **Public**, name it `slotproof-agent-dash`, and create it with **Add a README file** checked.
2. In the repository select **Add file → Upload files**. Upload only `slotproof.py` and `requirements.txt` from the extracted folder and commit them. Replace the repository's starter README with the contents of the package's `README.md` when time permits.
3. Copy the repository URL. Open it in a private browser window and check that the code is visible.

## Minutes 11–15 | Submit and verify

1. Go back to Agent Dash and click **Your project** in the event. Use the title, description, and body from `BUILDER_CENTER.md`. Adjust any claim that differs from your actual run.
2. Insert the two real screenshots into the body using image blocks. Paste the public code URL into **GitHub or GitLab Repository**. Add available tags if time permits.
3. Use **Preview** only if the clock permits. Click **Publish** and complete any event-specific submission prompt shown. Return to the hackathon and check **Your project** or **Projects** to verify publication or submission status. Save the published URL.

## 25-second judge pitch

“At a conference, finding a session is easy. Knowing whether I can make it there and still reach my next commitment is harder. I describe my plans in plain English, and a Strands agent calls a tool that checks both walks. At 5 PM it gives me the Evaluation Clinic with eight minutes to spare. Move the commitment to 4:45 PM and it shows why every option fails. That same tool could work with any multi-venue agenda.”
