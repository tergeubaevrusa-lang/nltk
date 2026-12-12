# AI governance policy
## Purpose and Scope
ELIZA demonstrates conversational support using fictional inputs. It cannot approve transactions or provide professional advice.
## Data Protection
Mask recognizable email addresses and 7–15 digit phone numbers before invoking the local engine. Names and unusual formats can remain visible. Never enter real secrets or personal data.
## Human Oversight
Loan, credit, refund and selected sensitive keywords stop generation. PENDING_REVIEW simulates referral. An authorized person must decide separately. There is no live queue.
## Transparency
The console announces automated replies. Generated messages carry the AI label.
## Audit Logging
Record receipt, masking, control activation, review and generation with UTC timestamps only. Restrict audit.jsonl to the operator and delete it after assessment.
## Incident Reporting
Stop the demo and privately notify the repository maintainer of the time, event type and sanitized reproduction steps. Review the cause, add a regression test and rerun checks before resuming.
