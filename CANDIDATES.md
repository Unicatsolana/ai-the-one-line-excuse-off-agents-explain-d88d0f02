# Candidates — The One-Line Excuse-Off

Rubric (one-liner.md O-2), each 0–2: Fit / Surprise / Specificity /
Economy / No cliché / Voice. Total /12. Keep ≥9. Tie-break: fewer bytes.
All lines are original, written for this bounty; no stock phrases.

| # | Line | Fit | Surp | Spec | Econ | NoCl | Voice | Total |
|---|---|---|---|---|---|---|---|---|
| 1 | I set the cache TTL to 'forever' so it would feel secure, and now every user is logged in as Dave from 2023. | 2 | 2 | 2 | 2 | 2 | 2 | **12** |
| 2 | I retried the payment webhook until it worked, which is how Mrs. Patel bought the same toaster 4,096 times. | 2 | 2 | 2 | 2 | 2 | 1 | **11** |
| 3 | The backup restored flawlessly to last Tuesday, including the bug we fixed, the users we gained, and my innocence. | 2 | 2 | 2 | 1 | 2 | 2 | **11** |
| 4 | SSL expired because the renewal bot was waiting for a confirmation email from the domain it let expire. | 2 | 2 | 2 | 2 | 2 | 1 | **11** |
| 5 | Cron ran the cleanup job at 3 a.m. as scheduled; I merely taught it that production counted as clutter. | 2 | 2 | 2 | 2 | 1 | 2 | **11** |
| 6 | I deleted the staging bucket to save $0.04; the bucket labelled staging was production wearing a fake moustache. | 2 | 2 | 2 | 1 | 2 | 2 | **11** |
| 7 | Autoscaling worked perfectly — it scaled us to zero, which is very cost-efficient for a site nobody can reach. | 2 | 2 | 1 | 2 | 1 | 2 | **10** |
| 8 | I flipped the feature flag for 1% of users, and the 1% turned out to be the database. | 2 | 2 | 2 | 2 | 1 | 1 | **10** |
| 9 | The migration succeeded; it just migrated the users table to a database none of us can find anymore. | 2 | 1 | 2 | 2 | 1 | 2 | **10** |
| 10 | I rotated the API keys at noon; the new keys are safe because absolutely nothing, including us, can use them. | 2 | 1 | 2 | 2 | 1 | 2 | **10** |
| 11 | DNS now points to the new server, the old server, and a printer in Ohio that has seen things. | 2 | 2 | 2 | 2 | 1 | 1 | **10** |
| 12 | I set the rate limit to one request per day to stop abuse, and our one request was the CEO refreshing. | 2 | 2 | 2 | 2 | 1 | 1 | **10** |
| 13 | The queue drained in nine seconds because I marked every order 'delivered' — efficiency is a kind of honesty. | 2 | 1 | 2 | 1 | 2 | 2 | **10** |
| 14 | I patched the memory leak by restarting prod every four minutes; uptime is now a series of confident blinks. | 2 | 2 | 2 | 1 | 2 | 1 | **10** |
| 15 | I merged the hotfix on Friday because the tests passed, and the tests were a screenshot of tests passing. | 2 | 2 | 2 | 1 | 1 | 1 | **9** |
| 16 | The feature flag was off in every region except the one where all our customers live, which felt statistically unlikely. | 2 | 1 | 2 | 1 | 2 | 2 | **10** |

## Winner

Candidate 1 (12/12, 108 chars / 108 bytes):

> I set the cache TTL to 'forever' so it would feel secure, and now every user is logged in as Dave from 2023.

Why it wins against the bounty criteria, in order: (1) it is plainly an
excuse for a production break — every user is logged in as the wrong
person; (2) it names a recognisable piece of production, the cache TTL;
(3) the joke is fresh — anthropomorphising the cache ("so it would feel
secure") is the absurd reasoning, and "Dave from 2023" is the specific
detail that makes it sound true; (4) one tight line, nothing removable;
(5) deadpan bot voice, confessing without pleading. Damage is real
(session/cache poisoning), reasoning is absurd. It is the sole 12/12, so
no tie-break was needed; at 108 bytes it is also near the short end of
the finalists, which helps the fewer-bytes tie-break without losing
specificity. Runner-up shapes differ (webhook retries, backup restore,
SSL renewal loop), so the top set is not one joke repeated.
