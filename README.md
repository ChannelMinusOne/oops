# Oops

Gemini's whole thought was "Oops, I did it again." The summary of it is 417 words long. It's called "My Internal Monologue: A Reflection on Recurrence".

![What Gemini thought: "Oops, I did it again.", 7 tokens. What you get to read: a page of 417 words titled "My Internal Monologue: A Reflection on Recurrence"](again.png)

Google doesn't show you what Gemini is thinking. It shows a summary, and [says so](https://aistudio.google.com/docs/thinking): "Pricing is based on the full thought tokens the model needs to generate, despite only the summary being output from the API." We looked at how long the thoughts are and how long the summaries are, in the public logs of 494 coding tasks.

Gemini 3.1 Pro thought for 4.4 million tokens. The summaries have 5.3 million words, and a word is at least one token. In 70% of its steps, the summary is longer than the thought.

| What Gemini thought | Tokens | Title of the summary | Words | The same words came back |
|---|---:|---|---:|---:|
| "Oops." | 2 | "My Thought Process" | 189 | 84 times |
| "Run it." | 3 | "The Urge to Execute and the Rationale Behind It" | 296 | 559 times |
| "Chain them." | 3 | "My Thought Process for Chain of Thought Reasoning" | 345 | 135 times |
| "Chain it." | 3 | "My Thought Process for Deconstructing and Summarizing Your Request" | 1,609 | 26 times |
| "Now run it." | 4 | "My Thought Process on Executing the Task" | 822 | 244 times |
| "Oops, I did it again." | 7 | "My Internal Monologue: A Reflection on Recurrence" | 417 | twice |
| "Run:" | 2 | "My Internal Monologue Leading to the Summary" | 1,496 | once |

"Chain them." is about two shell commands. The terminal takes one at a time. When it gets two, it answers "Please run each command separately OR chain them into a single command via && or ;". All 135 times "Chain them." came right after that message. The summary takes it for chain-of-thought reasoning.

"Run:" confused the summarizer most. It decides that "the text itself is missing in the prompt. I'll have to imagine a hypothetical text", imagines one about "biological evolution and decentralized AI architectures", and says how that could inform "my own research on [specific area of expertise, e.g., explainable AI, robust multi-agent systems]". Gemini ran `python3 -m django`.

![What Gemini thought: "Run:", 2 tokens. What you get to read: six bits of 1,496 words. What it did: python3 -m django](run.png)

And what had it done again? Sent two commands at once. In both sessions the terminal had just refused them, for the third and for the second time. Gemini did this 3,527 times, in 414 of the 494 tasks. Of the 144 times it thought nothing but "Oops.", 142 came right after that.

## How do we know what it thought?

The thought itself isn't in the logs. What is there:

- its length in tokens, for every step,
- the summary, which often quotes the thought: `the explicit instruction: "Chain them."`

Google has published the tokenizer of its open Gemma models. In it "Oops, I did it again." is 7 tokens long, and 7 is the length in the log. "Oops." is 2 and 2, "Run it." is 3 and 3, "Now run it." is 4 and 4. There is no room for anything else in the thought. For thoughts of up to 15 tokens, the first sentence in quotes has exactly the length from the log in 158 different summaries, one token less in 22 and one more in 13.

## The four Gemini models

How long the summary of a thought is, by the length of the thought. "Longer" means: more words in the summary than tokens in the thought.

| Tokens in the thought | Gemini 3.1 Pro: steps | median words | longer | Gemini 3.5 Flash: steps | median words | longer | Gemini 3 Flash: steps | median words | longer |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 to 5 | 4,871 | 41 | 100.0% | 0 | | | 0 | | |
| 6 to 10 | 4,395 | 43 | 99.9% | 827 | 134 | 100.0% | 2 | 68.5 | 100.0% |
| 11 to 20 | 6,099 | 43 | 98.7% | 2,744 | 109 | 100.0% | 12 | 110.5 | 100.0% |
| 21 to 50 | 7,671 | 47 | 71.9% | 9,004 | 120 | 100.0% | 81 | 92 | 100.0% |
| 51 to 100 | 4,427 | 64 | 49.6% | 6,672 | 156 | 98.6% | 166 | 121 | 95.2% |
| 101 to 200 | 3,667 | 75 | 47.0% | 4,824 | 222 | 91.7% | 248 | 160 | 66.9% |
| 201 to 500 | 3,807 | 88 | 25.8% | 3,599 | 299 | 46.8% | 968 | 260.5 | 6.1% |
| more than 500 | 2,068 | 293.5 | 2.3% | 3,487 | 521 | 2.3% | 930 | 344 | 0.1% |
| **all tokens** | 4,419,097 | | | 6,969,187 | | | 1,232,089 | | |
| **all words** | 5,255,427 | | | 7,269,299 | | | 657,442 | | |

Only answers that have a summary are in here. The logs of Gemini 3 Pro have none.

## The plan and what came out

The [plan](PLAN.md) was written after we had seen the texts and before the token counts.

1. The median thought behind an "oops" text has 3 tokens or fewer: **yes**, 2. Of 156 such steps, 144 have exactly 2 tokens.
2. For thoughts of up to 10 tokens the summary is longer in more than 90% of the cases: **yes**, in 99.96%.
3. For thoughts of more than 500 tokens in fewer than 10%: **yes**, in 2.3%.
4. All four Gemini models do it: **no**. Gemini 3.5 Flash does, 7.0 million tokens and 7.3 million words. Gemini 3 Flash does it for short thoughts, but it rarely has any, and its summaries together are half as long as its thinking. The logs of Gemini 3 Pro have no summaries at all.

## Is it only Gemini?

A thought in the logs of Claude and DeepSeek always has the same length when it has the same text. So that length may have been computed from the text we see, and comparing the two proves nothing. We compare with something that can't be argued about: everything the model wrote in that answer, thought, sentence and command together, in tokens.

| Model | Answers with a text | Text longer than the whole answer |
|---|---:|---:|
| Gemini 3.1 Pro | 37,018 | 14,749 (40%) |
| Gemini 3.5 Flash | 31,157 | 12,125 (39%) |
| Gemini 3 Flash | 2,407 | 199 (8%) |
| Claude Sonnet 4.5 | 35,551 | 0 |
| Claude Sonnet 4.6 | 20,777 | 0 |
| Claude Opus 4.5 | 501 | 0 |
| Claude Opus 4.6 | 418 | 0 |
| DeepSeek V4 Pro (shows the thinking itself) | 22,417 | 0 |

The logs of GPT-5.2, GPT-5.4, GPT-5.5 and Claude Opus 4.7 have no text to compare. OpenAI and Anthropic also write that what they show is a summary.

## Who was here before

- [Wyatt Walls](https://x.com/lefthanddraft/status/1991014655570157612) got Gemini's summarizer to talk about its own prompt in November 2025.
- [Delroy715](https://x.com/Delroy715/status/2120807002012270856) posted the whole prompt in November 2026.
- [Charles Bine](https://charlesbine.com/blog/catching-gemini-4s-thought-summarizer-mid-rollout/) found stock sentences in the summaries of Gemini 4, one of them 951 times.

## What this doesn't say

- Not that Google hides anything. It writes in its documentation that these are summaries, and that you pay for the thought and not for the summary.
- Not how it is today. The logs are from January to June 2026.
- Not why the same words come back. The same short thought may simply give the same summary.

## Do it yourself

```
python thoughts.py Gemini-3.1-Pro results/gemini-3.1-pro
python table.py results/gemini-3.1-pro
```

The first one reads the log straight from [OpenHands](https://index.openhands.dev), who ran the models and published everything. It's a big file and they pay for the traffic, so the results are already here: one line per step in `results/*.steps.csv.gz`, the summaries of the short thoughts in `results/*.texts.jsonl.gz`.

A word is anything between two spaces that has a letter or a digit in it.

Everything was counted twice, by two of us, with programs that share no code: `thoughts.py` here and the ones in [`second/`](second/). The second one looks only at answers with a tool call in them, so some of its totals are a little smaller. The other numbers are the same. DeepSeek was only counted there.
