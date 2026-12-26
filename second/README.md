# The second count

Written without looking at `thoughts.py`, from the raw logs. A word here is every piece between two spaces that has a letter or a digit in it.

`summaries.py` measures the thought and the text that is shown for it, in every answer of a model. `terminal.py` looks at what came right before the shortest thoughts. `logs.py` reads the archives, `runs.csv` says where they are.

## Is it only Gemini?

For Gemini the log has the length of the thought itself. For the Claude models and DeepSeek the length may have been worked out from the visible text, because the same text always comes with the same length, so comparing the two could prove nothing. That's why the fair test is a different one: **is the visible text longer than everything the model wrote in that answer**, thought, sentence and command together? That number is what the bill says, for every company.

| Model | Answers | With a visible text and a known total | The text has more words than the whole answer has tokens |
|---|--:|--:|--:|
| Gemini 3.1 Pro | 37,133 | 37,018 | 14,749 (40%) |
| Gemini 3.5 Flash | 31,251 | 31,070 | 12,125 (39%) |
| Gemini 3 Flash | 28,401 | 2,406 | 199 (8%) |
| Claude Sonnet 4.5 | 35,542 | 35,542 | 0 |
| Claude Sonnet 4.6 | 22,027 | 20,530 | 0 |
| Claude Opus 4.5 | 25,883 | 501 | 0 |
| Claude Opus 4.6 | 14,627 | 418 | 0 |
| DeepSeek V4 Pro | 23,471 | 22,417 | 0 |
| Claude Opus 4.7, GPT-5.2, GPT-5.4, GPT-5.5 | | no text in the logs | |

DeepSeek's text is the thought itself, so it can't be longer.

## Gemini 3.1 Pro, in numbers

- 37,005 answers have both a summary and a length: 4,419,097 tokens of thinking, 5,255,427 words of summary. In 25,749 of them (70%) the summary has more words than the thought has tokens.
- "Oops, I did it again.": 7 tokens, 417 words, the same text in two sessions. By then the terminal had refused two commands at once three times in one of them and twice in the other.
- "Chain them.": 3 tokens, 345 words, 135 times, always right after the terminal had asked for one command or a chain.
- "Oops.": 2 tokens, 189 words, 84 times. 82 of them right after the same refusal.
- The terminal said "Cannot execute multiple commands at once" 3,527 times in 414 of 494 sessions.

## Gemini 3.5 Flash, a side note

133 of its commands come with a thought but without a summary. Those thoughts took 6.8 million tokens, almost as much as the 31,070 that do have one. Most of them ran into a limit, at about 62,900 tokens.
