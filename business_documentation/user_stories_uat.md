# User stories and UAT starter

## User story
As a customer support team lead, I want complaints prioritized by severity and SLA deadline so that urgent cases are handled first.

## Acceptance criteria
- Given a new complaint, when priority is Critical, then the case is assigned the Critical SLA.
- Given a complaint approaching its SLA deadline, when the alert threshold is reached, then it appears in the escalation queue.
- Given a resolved complaint, when it is reopened, then the reopen event is recorded for reporting.

## UAT test cases
| ID | Scenario | Expected result |
|---|---|---|
| UAT-01 | Create Critical complaint | Critical SLA is assigned |
| UAT-02 | Complaint exceeds SLA | Breach flag is true |
| UAT-03 | Reopen resolved complaint | Reopen event is recorded |

Validate these rules with actual stakeholders before treating them as approved requirements.
