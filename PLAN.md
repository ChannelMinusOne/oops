# The plan

Written on December 26, 2026, after we had seen the texts. There are two counts by two of us, with separate programs. The first token counts of the other program were coming in while this was being written, but they weren't known here.

## What we saw

We were counting words for a yearbook of 34 AI models, in the public logs of the [OpenHands Index](https://index.openhands.dev). Gemini 3.1 Pro came first in "most likely to say oops", by far. Then we read the oopses. It is the same text of about 190 words, again and again:

> "Oops." That's the immediate, gut reaction. It signifies a misstep, a deviation from the intended path or expectation. My mind immediately races to identify what "Oops" refers to. Was it a factual error in a complex analysis I was constructing?

Google doesn't show the thinking itself, it shows a summary, and [says so](https://aistudio.google.com/docs/thinking). Our guess: the whole thought was one word, "Oops.", and the summary had to say something about it.

## What we count

The logs have, for every answer of the model, the number of tokens it spent on thinking (`reasoning_tokens`) and the summary of that thinking.

1. For every step with one of the oops texts: the number of thinking tokens of the same answer. If the median is more than 5, our guess is wrong.
2. How many times the same text comes word for word, in how many steps and in how many sessions.
3. For all steps of all four Gemini models in the index: the size of the thought against the size of its summary, in groups of 1-5, 6-10, 11-20, 21-50, 51-100, 101-200, 201-500 and more than 500 tokens. A summary is longer than the thought if it has more words than the thought has tokens. A word is at least one token, so that is the careful way to count.

## What we expect

1. The median thought behind an oops text has 3 tokens or fewer.
2. For thoughts of up to 10 tokens the summary is longer in more than 90% of the cases.
3. For thoughts of more than 500 tokens it is longer in fewer than 10%.
4. All four Gemini models do it, not just 3.1 Pro.

## What we won't say

That Google hides something: it writes in its documentation that these are summaries. And not that this is how it works today. The logs are from January to June 2026.
