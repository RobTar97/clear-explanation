# Install Clear Explanation

You need Node.js with npm and at least one [supported agent](https://skills.sh/docs). `npx` runs the Skills CLI, which puts each selected skill where your agent can find it.

## Choose an installation scope

Run this from a project directory to use the skill in that project and choose your agents interactively.

```sh
npx skills add RobTar97/clear-explanation --skill clear-explanation
```

Install `eli5` on its own for short explanations, or select both skills in one command.

```sh
npx skills add RobTar97/clear-explanation --skill eli5
npx skills add RobTar97/clear-explanation --skill clear-explanation eli5
```

Use `--global` to make it available across your projects. To choose agents from the command line, pass `--agent` with their CLI names. This example selects Codex and Claude Code.

```sh
npx skills add RobTar97/clear-explanation --skill clear-explanation --global --agent codex --agent claude-code --yes
```

To put the skill in every agent supported by the CLI, pass `--agent '*'`. This can create skill directories for agents you have yet to install. Use the interactive command if you want to select only the agents you use. [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills add RobTar97/clear-explanation --skill clear-explanation --global --agent '*' --yes
```

## Install from a checkout

Clone the repo, enter it, and use `.` to tell the CLI to read the files in the current directory.

```sh
git clone https://github.com/RobTar97/clear-explanation.git
cd clear-explanation
npx skills add . --skill clear-explanation
```

Add `--list` to preview the skill before installing. Use `--copy` if your system has trouble creating symbolic links. PowerShell users can run `npx.cmd` if their execution policy blocks the `npx.ps1` launcher. [Skills CLI reference](https://www.skills.sh/docs/cli)

## Use it in an agent

Ask “ELI5: What is quantum entanglement?” or “Explain like I’m five: why does a browser show the old logo?” In Codex, select `$eli5` for a short explanation or `$clear-explanation` for a specific format, such as a script or a worksheet. If you installed a skill during a session and the agent cannot find it, open a fresh session and check the same installation scope.

```sh
npx skills list
npx skills list --global
```

To refresh this one skill, rerun the same install command with the same scope and agent selection.
