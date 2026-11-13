# One-Minute Pitch Scorer

by [Marian Kamenistak](https://www.marian.coach/), engineering-leadership mentor

**Paste your one-minute pitch. Get a score out of 10, the words you repeat, how long it runs out loud, and the three fixes worth the most. You keep writing it; the skill coaches.**

Most coffees, intros and interviews open with the same question: "So, what do you do?" In my sessions I ask people to say their pitch as if we were having a beer, and then I give it a number. "No differentiator, no numbers" lands around 5. A pitch that leads with the outcome in money, tells one story and ends with a question back to me gets close to 8.

The skill does not write the pitch for you. When people bring me a pitch an AI wrote, even a "humanized" one, it ends up generic, and a senior listener can hear it. So the skill asks the questions that pull out your numbers and your story, and you write the words. It may show one sentence as an example, marked as one to rewrite in your own words.

## What you get

- **A score out of 10.** Five criteria, 0 to 2 each, and next to every level the words from your pitch that earned it.
- **A band.** First draft, Getting there, Almost ready, Ready. 8/10 is the bar before the conversations that count: the dream company, the senior referral, the final round.
- **The numbers.** Word count, time at 130 to 150 spoken words a minute (or your own recorded time), words you repeat, technology words, an abbreviation in your first sentence, where your first number shows up, and how you end.
- **Your next three fixes,** ranked by what each one adds, each with one question only you can answer.
- **No pitch yet?** Three questions that get the raw material out of you, so your first version is yours.

## What it scores

| Criterion | What a 2 looks like |
|---|---|
| Outcome, in money | A business outcome in money, or a reasoned approximation, near the start. Team size and deploy time are output; what the business got is outcome |
| Differentiator | A clear reason to pick you over four people with the same title, shown by your story |
| Potential | The next mission and why you are ready for it |
| One story, hooks in order | One story, one or two hooks, the heaviest first, the rest kept for the follow-up questions |
| Landing | Fits in 90 seconds, talks value not technology, ends on a question to the listener |

Delivery (energy, pace, whether you believe what you say) matters a lot and cannot be judged from text. Record yourself on the phone and listen once.

## Install

```
npx skills add marian-kamenistak/one-minute-pitch-scorer
```

Or copy this folder into `~/.claude/skills/`. The counting script needs Python 3 and nothing else.

## Use

```
/one-minute-pitch-scorer
```

Paste the pitch the way you would say it. Add the role you want and who will hear it (a recruiter, a CTO, a peer at a meetup). If you timed it out loud, give the seconds.

## Where it comes from

Distilled from 3,662 1:1 leadership sessions with engineering leaders since 2019. The criteria were first published as step 3 of [10x Your Market Value: The Tech Leader's 8-Step Playbook](https://www.marian.coach/blog/10x-your-market-value-tech-leader-8-steps/). The anchors rest on few scored pitches so far and get recalibrated as real runs come in. Version 1.0, 13 Nov 2026.

MIT license.
