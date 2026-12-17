# Sandhi version 5: the bets (approved 17 December 2026, UTC)

**Status: approved.** Drafted by Mantri. Approved by the author on 17 December 2026 (UTC), in chat, in these words: "This is an iterative process and I'm happy to move forward with what we have for the next hardware run." He was answering the question whether he approved the sixth draft, `sandhi-v5-bets-DRAFT-6-2026-12-17.md`, after the second reader's fourth pass. This file is that draft with its statements about its own status brought up to date in three places: this paragraph, the first lines of section 7, and section 9. Nothing else differs. The six drafts stay as dated records.

**What is fixed with it.** The scorer, `score_sandhi_v5.py`, third version, SHA-256 `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241`, unchanged by a byte since the fourth pass read it. The simulation, `sandhi-v5-bets-direction-simulation.py`, SHA-256 `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c`. This file's own digest is in `sandhi-v5-SHA256SUMS` beside it.

**Kinds.** The record's numbers are computed facts. The bets are a theory that new runs can count against. No cause is named for any line, state, duty, turn or gap.

**The three bets have not moved since the first draft's review.** Direction: within 8°, three or more of twelve counting against. Duty: each span 0.18 to 0.52, the mean 0.25 to 0.46. The gap: 0.05 or more. What has changed, three times now, is everything around them: how a value on a bound is read, which spans are read, what M0's reading is, and what happens when a file is missing or odd.

**What changed from the fifth draft,** all of it words:

| where | change |
|---|---|
| section 3 | The whole-number reading does change one duty on the record, on 21 October. The fifth draft said it changed none. |
| section 3 | What the convention for a value on a bound covers, and what it does not. |
| section 6 | The limits a fit's values are held to, as the scorer holds them. |
| section 7 | When the scorer writes a card, and that the card, not the printed summary, is the record. |
| section 8 | The late-monitor sentence no longer predicts what will be read. What a broken hand-back can do is listed, with what test 22's rule must therefore require. |

**Marking.** A rule that was completed after the first draft is marked *(a choice)* where it rests on nothing but my choosing it. Section 8 lists every such choice in one place.

## 1. What version 5 is

Version 4.1 with these changes, and nothing else new.

| version 4.1's outcome | in version 5 |
|---|---|
| the duty family (`threshold_duty`, `model_duty`) | **Replaced** by section 3.2. The level is allowed to move between dates. |
| the emissions family (four fixed emissions) | **Replaced** by section 3.1, direction from the same day's scan. |
| the correlation family (four quantities, with τ_c of 3 to 13 sweeps the nominal interval of one) | **Carried unchanged,** with version 4.1's scorer and its calibration through the actual design. |
| every monitor span SHARED | **Carried unchanged.** |
| the dwell description | **Carried unchanged.** |
| a CHANGE boundary where its probability was below five percent | **Carried unchanged.** |
| the difference of the two jobs' mean duties | **Carried as version 4.1 scored it:** reported against its interval, with no cutoff. |
| the counts of the boundary words, any likelihood rejection at one percent, the preference for the returned order | **Reported as version 4.1 reported them.** None of the three is among what counts against version 5, as none was a cutoff in version 4.1. |
| the shuffled job's weight | **Dropped.** Section 3.3 holds the scan's weight and the monitors' duty as two quantities. |
| the shuffled job's sd | **Dropped.** It never had an observed value to score. |

- **The carried outcomes are scored on M1 and M2 only,** by version 4.1's scorer, unchanged.
- **Where the two scorers print the same family,** version 4.1's scorer will still print its duty and emissions families. Those printed words are not version 5's. Version 5's words for duty and direction are the ones section 3 defines.
- **Each bet and each carried outcome is reported on its own.** Version 5 gives no single verdict, and no joint risk is claimed for the set.

**The three sentences the model carries stand:** it is a kinetic description and names no cause; the sweep clock is the returned order; the predictions are written before the run and are what can count against it.

## 2. The run the bets are for (design D5)

One qubit, ibm_fez's 143, the jobs one after another, meant to fall under one calibration stamp:

| order | job | design |
|---|---|---|
| 1 | M0 | the monitor at 5.6 µs, 300 circuits of 1,000 shots, as test 20's |
| 2 | S | test 7's scan |
| 3 | M1 | the monitor, as M0 |
| 4 | M2 | the monitor, as M0 |

No monitor on the record has run before its day's scan. The bets of section 3 are on M1 and M2. M0 is read by section 4. What happens if the stamp does change inside the run is in section 6.

## 3. The bets

**The readings, common to all three.**

- **A monitor span's sweeps.** Its rows are its whole repeats: those whose X circuit and Y circuit both ran all their shots in that span. A repeat that straddles two spans, or has a circuit whose shots were divided between spans, is whole in neither. A sweep is one shot index across those rows.
- **High or low, in whole numbers.** A sweep's Y total is the count of ones in it over the rows. The span's threshold is the midpoint of the 10th and 90th percentiles of those totals, by linear interpolation between neighbours in rank, which is the package's definition. Both are computed as exact fractions, with no floating point. A sweep whose total is above the threshold is high. A sweep exactly on it is low. Every sweep is counted.
- **Where this differs from the package.** The package computes the same threshold in double precision, and a sweep exactly on the threshold can then fall either way by the last bit. For these bets the whole-number reading governs. On the record's 30 spans of this kind (24 of the two-job design and the long job's six), 36 sweeps in 15 spans sit exactly on a threshold. The two readings agree on 34 of them. They differ on two sweeps of one span of 21 October, whose duty is 0.302 by whole numbers and 0.304 by the package. On the three dates that have a scan they agree throughout. Version 4.1's scorer keeps the package's reading for its carried outcomes.
- **Y is fixed as the quadrature.** Test 15 chooses the quadrature from each job's phase. These bets do not. If the lines turn far enough that Y no longer separates the states, spans stop being read, and the bets on them are not read.
- **A span is read** only if all of these hold: it has ten or more whole repeats *(a choice)*; each state has at least one sweep; and the mean Y of its high sweeps less that of its low sweeps is 0.55 or more. The number 0.55 is the separation test 21's rule uses. Nothing else of that rule is taken. A span that is not read enters no bet. Where it has two or more whole repeats, its duty and sharing ratio are kept in the card.
- **A state's position** in a span is the mean of its sweeps' X outcomes and of their Y outcomes.
- **The scan's two lines** are placed at 5.6 µs from its two-line fit, in the package's own convention. **The high line** is the one whose Y is the larger there. Which fitted line that is, is worked out afresh from the new fit.
- **The centre** is the scan fit's c, in both X and Y.
- **A value on a bound.** Every other quantity that is compared with a bound of a bet, a gate or a time limit is computed in double precision. The double's shortest decimal spelling that reads back to the same double is then rounded to ten decimal places, half to even, and only then compared with its bound. A value on a bound is on it: "within 8°" includes 8°, "0.55 or more" includes 0.55, "below 0.05" does not include 0.05.
- **What that convention does not cover:** the package's own correlation lag, which feeds only the printed errors; the check that a fit's values lie inside their limits; and the check on a label's scheduled wait. Those are compared directly.
- **Times** are read to the microsecond, and finer digits are dropped. A time with no zone is read as UTC.

### 3.1 Direction (two states in each span set against the scan: 12 comparisons with six spans)

**The bet:** each state's direction about the centre lies within **8°** of the direction the same run's scan gives for its line. The direction is the angle of (X − c, Y − c). The distance is the shorter way round.

**Counts against the model:** 3 or more of 12 outside 8°. With another number of comparisons read, one quarter or more of them, rounded up *(a choice)*. The bet can hold with one or two comparisons outside.

**What this rule is and is not.**

- **It is a decision rule. Its risk is not calibrated.** The tolerance and the count were chosen on the same three dates the rule is drawn from.
- **The record:** 36 comparisons on three dates. Mean size 1.76°; largest 5.88°. The date means are −1.69°, +1.27° and +2.22°. The spread within a date about its mean is 1.44°. After the date means are taken out, a span's two states move together (correlation 0.77 over 18 pairs).
- **The simulation** (`sandhi-v5-bets-direction-simulation.py`, one million draws a case) gives the chance of 3 or more misses under three definitions of the spread between dates, each doubled because three dates fix it poorly:

  | the spread between dates, doubled | twelve independent residuals | six (a span's two states share one) |
  |---|---|---|
  | 3.33° (dividing by three) | 4.3% | 3.9% |
  | 3.54° (root mean square about zero) | 5.6% | 5.1% |
  | 4.08° (the sample's standard deviation) | 9.6% | 8.9% |

  Without the doubling all three are below 0.2%.
- **What the simulation assumes:** a date brings one offset, normal and centred on zero, common to all twelve comparisons; the residuals are normal and independent of it; all twelve are read. Three dates establish none of that. In the doubled cases with twelve residuals, between 48% and 61% of the failing draws have the offset inside 8°, so the count is not a test of the offset alone.
- **None of these numbers is the rule's risk.** They show how far it moves with choices no record settles.
- **Beside:** on the record, another day's scan missed by 7° to 18° on average. The report gives how far the new scan's directions sit from those of 17 November, and draws nothing from it.

### 3.2 Duty (each read span of M1 and M2, and their mean)

**The bets:** each span's duty in the high state lies between **0.18 and 0.52**; the unweighted mean of the spans lies between **0.25 and 0.46**. Both ends of both ranges are inside.

**Counts against the model:** the mean outside its range, or 2 or more of 6 spans outside theirs. Either alone counts. With another number of spans read, one third or more of them, rounded up, and never fewer than two *(a choice)*.

**The record, described as it is.**

- **The design the bet is for** (two jobs of 300 circuits and 1,000 shots) has run on four dates: 24 spans, 0.216 to 0.451, with run means 0.330, 0.341, 0.2995 and 0.392, all by the whole-number reading. The package's reading differs in one place: 0.304 for one span of 21 October where whole numbers give 0.302, and 0.2998 for that run's mean.
- **Beside, not inside:** test 17's long job, one job of 600 circuits, six spans, 0.246 to 0.353, mean 0.313.
- **Left out, and why:** test 17's two short jobs (250 circuits, 500 shots, spans of 8 to 16 s against about 27 s) read 0.142 to 0.526 over six spans. Two of those lie outside the span bounds. They are left out for their shot count and span length. A reader who would pool them should know the bounds would then already be broken.
- **The bounds are the record's range, widened.** They carry no calibrated risk, and no rule is given for how far the level may move between dates.
- **Every read span counts equally,** whichever job it came from, and a span stays in this bet whatever the stamp did *(a choice)*.

### 3.3 The gap between the scan's weight and the monitors' duty

**The quantity:** G = w − d, where

- **w** is the scan fit's weight of the high line (1 − b if the high line is the one at Δ0 − δ, b if it is the other);
- **d** is the unweighted mean of the high-state duties of the spans of M1 and M2 set against the scan (section 6).

**The bet:** G is **0.05 or more**.

**Counts against the model:** G below 0.05, a reversal included.

- **The record:** 0.2037, 0.2067 and 0.1226 on the three dates.
- **0.05 is a chosen floor.** The smallest gap on record is 0.12259, and any floor below that would fit the record. I chose less than half of it, and I have no derivation for it.
- **Reported beside:** the fits file's 90% interval for b, turned into one for w on the assumption that the high line is the one the point fit names; and the error of d by the package's `time_average_sd`, combined as if the spans were independent. Neither is a full account of the error. Where a span's correlation time was not measured, the package puts a placeholder in its place, and the error printed for that span is then a placeholder too and is marked so. A gap just below the floor counts against the rule and does not show the gap is zero.
- **w is a coefficient of the fit.** It is not shown to be the share of time the scan spent on that line. The three fits on the record are poor by their own weights (χ² per degree of freedom 2.3, 3.9 and 8.1).

## 4. M0, which the model does not bet on

The record cannot tell whether the gap goes with the job's design or with its place in the order, because the scan always ran first. One run with a monitor in front cannot tell either. What it can give is a description of where M0's duty sits. The test's rule, not the model, fixes that description before the run.

With **Z** the unweighted mean of the duties of M0's read spans, and **w** and **d** as in section 3.3:

- Z is **near the monitors** if it is within 0.06 of d.
- Z is **near the scan** if it is within 0.06 of w.

| near the monitors | near the scan | reading |
|---|---|---|
| yes | no | **NEAR THE MONITORS** |
| no | yes | **NEAR THE SCAN** |
| yes | yes | **NEAR BOTH** |
| no | no | **NEAR NEITHER** |

**The reading is NOT READ** when any of these holds, taken in this order:

1. bet 3.3 is not read;
2. fewer than two of M0's spans are read *(a choice)*;
3. M0 did not end before the scan began (an M0 that ends at the very time the scan begins is not read);
4. M0 ended more than 600 s before the scan began *(a choice)*;
5. the stamps file shows a change at or after M0's start and before the scan's start.

**What the readings are.**

- **They describe closeness and nothing more.** They name no reason for it.
- **They are coarse.** By the package's formula a monitor job's mean duty carried an error of 0.028 to 0.038 on the record's six jobs, about half the margin. Nothing fixes that for a new job. The same underlying duty before and after the scan can read as near or not near by chance. The distances Z − d and w − Z are in the card when one of the four words is given.
- **0.06 is a chosen margin,** carried from the first draft with no derivation.
- If no M0 is handed in, the word is NO M0 IN THIS RUN. Design D5 has one, and test 22's rule will require it.
- M0's duties by span, its sharing ratios, and its directions and lengths against the scan are reported beside the bets and are in none of their counts. Z and its error are printed whenever any of M0's spans is read, even when the word is NOT READ.

## 5. Reported beside, and not a bet

- **Each state's length** about the centre, as a share of its scan line's length, for M0, M1 and M2. On the record it ran from 0.68 to 0.98, and the first monitor after the scan read shorter on two of three dates.
- The scan's two frequencies, its weight, and its directions less those of 17 November.
- Nothing on ibm_kingston. Test 21 gave no second qubit.

## 6. When a bet is not read

A bet that is not read counts neither for nor against the model.

**The stamps file.** The hand-back carries a file that names its source, the stretch of calibration history that was read, and the time of every change of stamp in it. The scorer will not start without one. A stamps file that cannot be read, or lacks any of those three, cannot be used: the scan-side readings are then not read, and the duty bet is still scored. Where its times come from, and how the stretch is shown to be complete, is for test 22's rule to fix. The scorer cannot check that.

**The scan can be used** for the scan-side readings (3.1, 3.3 and section 4) only if all of these hold:

1. the fits file holds a two-line fit under the named job, and its seven values are numbers inside these limits: c from 0 to 1; A above 0 and up to 1; τ′ from 0.5 to 10,000 µs; Δ0 within 0.3 MHz of zero; φ0 from 0 to 2π; δ from 0 to 0.3 MHz; b from 0 to 1. The frequency limits are the package's for a one-line fit, and are wider than the 0.125 MHz that test 7's two-line fit keeps Δ0 and δ to (section 8);
2. the package's word for the scan is TWO FIXED FREQUENCIES;
3. its two lines are 0.55 or more apart in Y at 5.6 µs *(a choice: the same number the spans' gate uses)*. Where they are not, no high line is named;
4. the stamps file can be used, and its stretch covers the whole run, from the first span of any job to the last;
5. the stamps file shows no change from the scan's start to its end, both ends included.

**Two sets of spans** among those of M1 and M2:

- **the read spans** pass the gate of section 3;
- **the spans set against the scan** are the read spans that also began no earlier than the scan's end and no more than 600 s after it *(a choice)*, and ended before any change of stamp that came after the scan.

| bet | uses | is not read when |
|---|---|---|
| 3.1 direction | the spans set against the scan | the scan cannot be used, or fewer than four such spans remain *(a choice)*, or no direction can be read |
| 3.2 duty | the read spans | fewer than four are read *(a choice)* |
| 3.3 the gap | the spans set against the scan | the scan cannot be used, or fewer than four such spans remain |
| section 4, M0 | M0's read spans, and 3.3's w and d | as section 4 lists |

**Inside 3.1,** a state whose length about the centre is below 0.05 gives no direction, and its comparison is left out of the count *(a choice)*.

**An unusable scan does not stop the duty bet.** 3.2 needs no scan.

**The design is enforced, and files that disagree are refused.** The scorer gives INPUT REFUSED, with its reason, and scores nothing, when:

- a monitor job is not test 20's monitor: 300 circuits of 1,000 shots, a readout pair, 148 repeats of X then Y at a scheduled wait of 5.6 µs, a readout pair, labelled in that order;
- a job's labels, counts, arrays and spans do not agree with each other: a count that is not 1,000 shots, an array that does not sum to its count, an array with no circuit, a circuit whose shots across the spans do not add to 1,000, a span with no number, times or duration;
- a file does not name ibm_fez, qubit 143 and a job id, or two jobs carry one id, or the scan's fit and the scan's counts do not name one job;
- a time in a counts file cannot be read.

That is a fault of the hand-back, to be put right, and no reading of the run. A circuit whose shots the provider divided between two spans is not such a fault: its repeat is whole in neither span, and the rest is read.

**If the scorer itself fails,** it gives SCORER ERROR and scores nothing. That is a fault of the scorer, to be reported, and no reading of the run.

**On the record** the longest time from a scan to a monitor span was 371 s, and each run's three jobs recorded one stamp. The spans of the two-job design had 48 to 50 whole repeats. The short jobs that section 3.2 leaves out had as few as 24.

## 7. The scorer

`score_sandhi_v5.py`, third version, hashed with the bets and with `sandhi-v5-bets-direction-simulation.py`. Its own text, and every card it writes, call it a draft that is not hashed. That label is now out of date. It is left as it is, so that the scorer stays byte for byte the file the fourth pass read. Its digest identifies it, not its label.

- **What it reads:** the stamps file; the scan's counts file, for its span times, and fits file; each monitor's counts file and per-shot arrays. It makes no fit of its own, and it trusts the fits file for the fit and the package's word. That the fit was made as test 7's rule says, from this scan's counts, is for the hand-back and test 22's rule to show.
- **What it uses from the package** (v0.11.0, which needs numpy and scipy): the sharing ratio, the correlation lag and `time_average_sd`. It does not use the package's threshold or its split of sweeps for any bet. It does call the package's reading for the lag, and it keeps the package's duty beside its own.
- **What it does not score:** version 4.1's carried outcomes.
- **Given every argument it needs and an output file it can write, it writes a card** before it prints: the words for the bets, or INPUT REFUSED, or SCORER ERROR. Run without an argument it needs, or in a self-test mode, or with an output it cannot write, it writes no card.
- **The card is the record.** For each span with two or more whole repeats it holds the repeats, the duty, the number of sweeps on the threshold, the package's duty, the sharing ratio and, where both states have sweeps, whether the lag was measured. The printed summary is a convenience and leaves some of that out.
- **Its checks on itself:**
  - 36 worked cases of the rules (`--worked-cases`);
  - the rules against exact fractions (`--grid`): section 4 on 1,030,301 triples, the other bounds on 124,806 cases, and high-or-low on 1,144 made-up spans holding 1,221 sweeps exactly on a threshold, with no disagreement;
  - the second reader's 45 file cases of its second pass: the same words as the second version gave on all 45;
  - the second reader's 135 file cases of its third pass: 99 scored, 36 refused, none stopped. 68 differ from the second version: the two threshold cases now read as exact arithmetic reads them, M0 ending at the scan's start is not read, files the second version stopped on now end in a word, and files that are not the designed job are refused. The run log sets every case beside what the second version gave.
- **The second reader's fourth pass** replayed all 180 earlier cases, and by its own count checked the whole-number split on 2,812 made-up spans of every number of rows from 1 to 148, with no disagreement. It could not rerun the record.
- **On the record,** with the day's monitors in the places of M1 and M2, it returns the desk check's numbers on all three dates. Those dates made the bets, so this checks the code and scores nothing.
- **On made-up runs** (`make_synthetic_d5.py`) it was run on eight, and on five more stamps files. Their monitors follow test 20's layout. Their scan is a stub: chosen fit values and two span times, with no fitter run. Everything in them is synthetic.

Reading emissions by threshold in place of version 4.1's hidden-state fit changes the quantity and what it depends on. That is a choice of this draft.

## 8. Limits, stated before anyone else states them

- **The direction bet was found after the first form failed,** on the same three dates it is drawn from. Its bounds are in sample, and neither pass of the second reader could put a risk on its count.
- **Three dates** fix the spread between dates poorly.
- **The gap** rests on three dates of one qubit. I found it while looking for something else, and one side of it is a fit's coefficient.
- **The duty bounds** are a widened range.
- **These numbers rest on my choice and on no record:** ten whole repeats; four spans for a bet and two for M0; 600 s; the 0.05 length; the 0.55 between the scan's lines; the scaling of the two counts to other numbers of spans; the 0.05 floor; the 0.06 margin; ten decimal places, half to even, on the shortest decimal spelling; the microsecond; one millionth of a microsecond on a scheduled wait; two whole repeats before anything is computed for a span.
- **These ways of reading are choices as well:** states read by threshold and not by version 4.1's hidden-state fit; Y fixed as the quadrature; only the number 0.55 taken from test 21's rule; a sweep on the threshold read low; every span weighted alike whichever job it came from, so that one job may supply every comparison; duty kept across a change of stamp; M0 described by two distances with no regard to their sign; the scan's stretch closed at both ends and a span's end strict; a change at M0's start counted and one at the scan's start left to the scan's own rule; a time with no zone read as UTC; the package's fit bounds taken as the test of a usable fit; and the design enforced at the door.
- **A gate can remove a miss.** A span whose states are less than 0.55 apart in Y leaves every bet, and with it any miss it carried. The gate is applied by rule and before any bet is counted, but it can still turn a run that would count against into one that is not read. The report lists every span that was not read, with its duty.
- **The 600 s clause can cost a bet.** If every span of the second monitor begins more than ten minutes after the scan, only the first monitor's spans can be set against it, and the scan-side readings need four of those. On the record the first monitor had three spans, and the second began 139 to 315 s after the scan.
- **The errors printed beside** treat spans as independent and take a stationary two-state process. They leave out the scan's own error and any drift.
- **The scorer has been wrong three times.** Its first version failed on values at a bound and on a span with no whole repeat. Its second left the one bound the data makes, a sweep's threshold, to floating point. Its tests are now far wider, and they are still tests I and one reader thought of. The fourth pass found no wrong word on a run returned in the runner's format.
- **What a broken hand-back can do.** The fourth pass showed that on files that are malformed or contradict themselves the scorer can give a wrong word, or SCORER ERROR where the duty bet should still have had its word. Its cases: an arrays file holding two arrays under one name; a JSON file giving one field twice; span numbers that are not distinct whole numbers; a number in the fits file too large to be an ordinary number; a fit with a frequency between 0.125 and 0.3 MHz.
- **What the scorer does not read.** It scores a run whose files contradict each other in fields it never opens: a span's duration against its own times, a declared number of shots, the fit's own target, the scan's counts, the kind of a readout circuit.
- **What that asks of test 22.** None of those can come from a runner that writes each value once in the format of test 20's hand-back, with spans numbered by successive whole numbers and a fit made by the package. Test 22's rule must bind the runner to that format, and the hand-back's own checks must show it was kept. Until it does, this limit is open.
- **A label's scheduled wait** is compared directly with its tolerance. Test 20's labels read 5.6000000000000005 µs, far inside it.
- **The second reader's independence was limited** on all four passes, as its reports state.
- **Nothing here says why** the lines turn, the length falls short, or the duty differs between jobs.

## 9. Order from here

1. Approved by the author on 17 December 2026 (UTC).
2. This file, the scorer and the simulation are hashed, and the digests are posted in a public issue.
3. Test 22's rule (design D5) is drafted against the rule checklist and the reports' lists, approved, hashed and posted, and Mantri's expectations are sealed.
4. The run. **No job runs on fez 143 before step 2.**
