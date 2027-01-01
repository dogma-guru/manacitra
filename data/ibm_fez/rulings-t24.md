# Test 24: the author's rulings

Both were given in one message on 1 January 2027 at 03:15:05Z (UTC), before the go and before any job was submitted. No data of this test existed. They answer the two questions of `prego-report-t24.md`. The author's words:

> Rulings for test 24, from the author, 1 January 2027 (UTC). None changes the rule's text, a word or a threshold.
>
> 1. A result that cannot be fetched.
>    - Once a job's own status is done, try to fetch its result once a minute for 30 minutes. Do not then treat it as failed. Go on trying once every five minutes, for two hours in all from the first failed try.
>    - Tell me at the first failed try. Read the stamp every five minutes through the wait.
>    - If the result is fetched within the two hours, the job has its result and the run goes on. Record the lateness and its reason. The bets file's time limits read what follows.
>    - If the two hours pass, or I end the wait sooner by a dated ruling, the job is treated as failed: by the table's first row if it is job 1, by its second if it is job 2, 3 or 4.
>    - The same holds for a monitor job's per-shot outcomes.
>    - A job whose own status is failed or cancelled is failed at once.
>
> 2. A job 1 the service refuses: yes, as you proposed.
>    - "Once submitted" means once you have made job 1's one submission. A refusal by the service is the table's "refused". Record it with the service's message, less any identifier. Do not make the submission again.
>    - Jobs 2 to 4 go in, each as section 3 says. Version 5's scorer is run with no M0.
>    - The date clause reads the same way: jobs 2 to 4 follow under the same go whatever the clock says.
>    - A submission call that ends with no answer (a timeout or a dropped connection), for any job: look for a job carrying the tag t24 that the call made, for up to five minutes. If there is one, it is that job and the run goes on with it. If there is none, the submission is treated as refused. Do not make the call a second time in either case.
>
> Count both as rulings in your report.

## How the runner applies them

- IBM's client sends a submission again by itself after some server errors. That is turned off, so one submission is one call.
- A server error (500 and above) may hide a job that was made, so it is looked up by its tag, as a call with no answer is. An answer of 400 to 499, a timeout (408) aside, is a refusal at once.
- **What ruling 2 does not cover:** if the lookups themselves get no answer for five minutes, the runner cannot tell whether there is a job. It then submits nothing, tells the author, and goes on looking until a lookup answers.
- So that every call ends, a submission with no answer for 300 s and a read with none for 120 s count as timed out.
