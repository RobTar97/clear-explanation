# Clear Explanation

![A tangle of blue pencil marks becomes three connected shapes and then a single clear point.](docs/images/clear-explanation.webp)

Clear Explanation is an Agent Skill for turning a difficult idea into something your audience can understand and use. Give it the idea, the audience, and the format. It helps you choose what to explain first, which example to show, and how to check that the explanation makes sense.

## Install

Run this in a terminal with Node.js and npm. Choose the agents you want to use when prompted.

```sh
npx skills add RobTar97/clear-explanation --skill clear-explanation
```

Then try this in your agent:

> Use `clear-explanation` to write a 35-second TikTok for beginner Japanese learners about when to use に and で for locations. Give me the voiceover, what to show, on-screen text, and a question with a reveal.

For a global install, agent selection, or a local checkout, see the [installation guide](docs/installation.md).

### Install the short ELI5 skill

Use `eli5` for a quick plain-language explanation. Both skills recognize “ELI5” and “explain like I’m five” in an ordinary prompt.

```sh
npx skills add RobTar97/clear-explanation --skill eli5
```

Try “ELI5: What is quantum entanglement?” In Codex, you can also select `$eli5` directly.

## See the difference

**Original** · For unit fractions, magnitude decreases as the denominator increases.

**Explained** · Start with two same-sized bars. Cut one into three equal pieces and the other into four. One third is bigger than one fourth because cutting the same amount into more pieces makes each piece smaller.

![Two equally long bars divided into thirds and fourths. One third, highlighted in the top bar, is longer than one fourth in the bottom bar.](docs/images/thirds-and-fourths.webp)

The picture holds the size of the whole constant so you can see what the number of pieces changes. In a lesson, you can then ask which is larger, one fifth or one sixth of the same whole, and ask the learner why. [See this example as a video and a lesson](docs/examples.md).

### Try a harder idea

In one quantum experiment, Alice and Bob each get a string of random-looking results. A pattern appears when they line up their records pair by pair.

[![In six example trials, Alice and Bob each see a random-looking row of results. A final reveal highlights the matching results for every pair.](docs/images/entanglement.gif)](docs/plain-language-explainers.md#eli5-what-is-quantum-entanglement)

[Read the full explanation and see how browser caching works](docs/plain-language-explainers.md).

### ELI5 GIF gallery

| Science | Math |
| --- | --- |
| <img src="docs/images/sky-colors.gif" width="320" alt="Short and long paths through the atmosphere reveal why daylight looks blue and sunsets look warmer."><br>**Mechanism · Two light paths**<br>[Why sunsets look red](docs/subject-guide-examples.md#science-why-is-the-sky-blue-by-day-and-red-at-sunset) | <img src="docs/images/class-averages.gif" width="320" alt="A table compares an average of 80 across two classes with the combined student average of 90."><br>**Worked example**<br>[Why class sizes change the average](docs/subject-guide-examples.md#math-why-can-averaging-two-class-averages-give-the-wrong-result) |

| Software | Language learning |
| --- | --- |
| <img src="docs/images/dns-lookup.gif" width="320" alt="A browser looks up an address through a DNS resolver, then requests the page from the web server."><br>**Mechanism · Request walkthrough**<br>[What DNS does](docs/subject-guide-examples.md#software-what-does-dns-do-when-i-type-a-website-name) | <img src="docs/images/tokyo-tense.gif" width="320" alt="Two five-year timelines show one period leading up to now and another that ended earlier."><br>**Matched comparison**<br>[I’ve lived vs. I lived](docs/subject-guide-examples.md#language-learning-ive-lived-or-i-lived) |

## What you can make

| If you’re making | The skill helps you write |
| --- | --- |
| A short or long video | Spoken lines, the visual that shows the idea, readable on-screen labels, and an estimated timeline |
| A blog, help page, or FAQ | A direct opening, a concrete example, and the conditions readers need to make the right decision |
| A lesson or worksheet | A worked model, guided practice, an independent task, and an answer key that explains the reasoning |
| A language lesson | A natural example pair, the difference in meaning or form, and a fresh sentence to try |

## Explore the project

- [Skill instructions](clear-explanation/SKILL.md) and [technique guide](clear-explanation/references/techniques.md)
- [ELI5 rules](eli5/SKILL.md) and [techniques by subject](clear-explanation/references/subject-guide.md)
- [Prompts and sample outputs](docs/examples.md) and [evaluation prompts](evals/evals.json)
- [Contributing](CONTRIBUTING.md), [changelog](CHANGELOG.md), and [MIT license](LICENSE)
- [Artwork, prompts, and animation source](docs/artwork.md)
