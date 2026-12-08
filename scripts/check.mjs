import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { basename, dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('..', import.meta.url));
const skillDir = join(root, 'clear-explanation');
const skillPath = join(skillDir, 'SKILL.md');
const skill = readFileSync(skillPath, 'utf8').replaceAll('\r\n', '\n');
const frontmatter = skill.match(/^---\n([\s\S]+?)\n---\n/)?.[1];
assert(frontmatter, 'SKILL.md needs YAML frontmatter');
assert.equal(frontmatter.match(/^name: (?<name>[a-z0-9-]+)$/m)?.groups.name, basename(skillDir));
const description = frontmatter.match(/^description: >-\n(?<value>(?:[ ]{2}[^\n]+\n?)+)/m)?.groups.value.trim();
assert(description?.length > 0 && description.length <= 1024, 'Use a non-empty description of at most 1024 characters');
assert.match(frontmatter, /^license: MIT$/m);
assert.equal(readFileSync(join(skillDir, 'LICENSE'), 'utf8'), readFileSync(join(root, 'LICENSE'), 'utf8'));

const referenceNames = readdirSync(join(skillDir, 'references')).filter((name) => name.endsWith('.md'));
for (const name of referenceNames) {
  assert(skill.includes(`](references/${name})`), `Link ${name} from SKILL.md`);
}

const docs = [
  'README.md',
  'CONTRIBUTING.md',
  'CHANGELOG.md',
  'docs/installation.md',
  'docs/examples.md',
  'docs/artwork.md',
  'docs/plain-language-explainers.md',
  'clear-explanation/SKILL.md',
  ...referenceNames.map((name) => `clear-explanation/references/${name}`),
];
for (const document of docs) {
  const path = join(root, document);
  const markdown = readFileSync(path, 'utf8');
  for (const [, link] of markdown.matchAll(/\[[^\]\n]*\]\(([^\s)]+)\)/g)) {
    if (/^(?:[a-z][a-z0-9+.-]*:|#)/i.test(link)) continue;
    const target = resolve(dirname(path), decodeURIComponent(link.split('#')[0]));
    assert(!relative(root, target).startsWith('..') && existsSync(target), `${document} links to missing repo file ${link}`);
  }
}

const suite = JSON.parse(readFileSync(join(root, 'evals/evals.json'), 'utf8'));
assert.equal(suite.skill_name, basename(skillDir));
assert(suite.evals.length > 0);
assert.equal(new Set(suite.evals.map(({ id }) => id)).size, suite.evals.length, 'Evaluation IDs must be unique');
for (const { id, prompt, expected_output, expectations } of suite.evals) {
  assert(prompt?.trim() && expected_output?.trim() && expectations?.length, `Evaluation ${id} needs a prompt and checks`);
}

console.log(`Verified skill metadata, ${docs.length} documents, and ${suite.evals.length} evaluation prompts.`);
