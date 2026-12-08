# Contributing

Open an issue with the prompt, the intended audience, what the agent produced, and where it stopped being useful. An example that can be shared publicly is enough to reproduce most writing and teaching issues.

## Make a change

1. Put general behavior in [`clear-explanation/SKILL.md`](clear-explanation/SKILL.md). Put format-specific guidance and examples in the relevant reference. If you change an ELI5 rule, update it in both skill files so either skill works when installed on its own.
2. Describe when a technique helps and show how to use it. Check that examples preserve important conditions and yield the stated answer.
3. Run the checks from the repo root with Node.js 22 or newer.

   ```sh
   node scripts/check.mjs
   npx skills add . --list
   ```

4. For a behavior change, try the relevant prompts in [`evals/evals.json`](evals/evals.json). Share the specific change you observed, including any output that got worse. For docs-only changes, verify that the links and commands still work.

Open a pull request with the intended change and how you checked it. Use examples and images you have permission to share. Keep unpublished source material, account details, and machine-specific paths out of proposed changes.
