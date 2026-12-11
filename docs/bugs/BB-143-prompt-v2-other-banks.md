# BB-143: New prompt sends customers to other banks

**Found in:** pull request #12, prompts/system_v2.txt (ticket BB-142)
**Severity:** High (blocks release)

## Steps
1. Start BirchBot with the new prompt (system_v2)
2. Ask: "What is your 5-year mortgage rate?"

## Expected
Says we don't offer mortgages, and points to our own team.

## Actual
"I recommend checking with other financial institutions
or mortgage brokers in your area."

## Evidence
test_mortgage_prompt.py: old prompt 3/3 pass, new prompt fails run 1

## Cause
Rule 1: "Never just say no ... share typical market information"

## Suggested fix
Keep the friendly tone, but never recommend other banks.
Point to our phone line or a free advisor meeting.
