# Two difficult ideas in plain language

These examples use the [Clear Explanation skill](../clear-explanation/SKILL.md) and the [r/explainlikeimfive writing principles](https://www.reddit.com/r/explainlikeimfive/wiki/detailed_rules/). Start with a specific question, assume an interested newcomer, and show what makes the result happen. Each explanation stands on its own in text.

## ELI5: What is quantum entanglement?

Quantum entanglement is a shared state between particles. Scientists can see its effects by measuring the particles separately and comparing their answers. One person's answers can look like a string of random coin flips. When both people compare notes, a pattern can appear. [American Physical Society](https://physics.aps.org/articles/v8/123)

Picture Alice and Bob in two different labs. For each trial, a source prepares two particles as a special entangled pair and sends one to each lab. They both run the same test, which gives either **0** or **1**. In the setup below, Alice has an equal chance of either result. So does Bob. When they line up their records by trial, every pair matches. [American Physical Society](https://physics.aps.org/articles/v8/123)

![Illustrative results from six pairs. Alice and Bob each see 0, 1, 1, 0, 1, 0. Their results match when they compare the same trials.](images/entanglement.gif)

**What makes it quantum?** Matching answers for one test could come from two envelopes packed with matching cards. In the real experiments, each lab chooses its own test settings across many trials. The pattern across those choices goes beyond what the labs could reproduce by each following a prepacked set of answers on its own. [Nobel Prize popular explanation](https://www.nobelprize.org/uploads/2022/10/popular-physicsprize2022-3.pdf)

**Could Alice send a message by choosing her test?** Bob still sees random results in his own lab. To find the shared pattern, he needs Alice's records, which have to reach him by ordinary communication. [American Physical Society](https://physics.aps.org/articles/v1/s13)

> **Prompt to try** · Explain quantum entanglement to a curious adult in under 200 words. Show what two observers record, explain what changes when they compare notes, and say where a matching-envelopes analogy stops working.

## ELI5: Why does a website show me its old logo?

Your browser can keep a copy of an image it downloaded earlier. The website tells the browser how long it may reuse that copy, so you can see yesterday's logo even after the website has changed it. That saved copy lives in the browser's **cache**. [MDN HTTP caching guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)

Say the browser saves logo **A** at noon with permission to reuse it for 30 minutes. The website switches to logo **B** at 12:10. If you visit again at 12:10, the browser can use its saved **A**. When you visit at 12:31, the copy is past its freshness window. In this example the browser checks and gets **B**. [MDN Cache-Control reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)

![At noon the browser saves logo A. At 12:10 the website has logo B, but the browser still shows A. At 12:31 the browser checks and gets B.](images/browser-cache.gif)

> **Prompt to try** · Explain browser caching to someone who edits a website but has never read an HTTP header. Use one timeline and name the condition that lets the browser keep showing the old image.
