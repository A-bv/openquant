"""Open every card of the deck in Node.js and check that its numbers are filled in."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parents[1] / "site"

# A minimal page: just enough for the deck's own script to draw a card.
SCRIPT = r"""
const fs = require('fs'), site = process.argv[1];
const page = fs.readFileSync(site + '/companion.html', 'utf8');
const code = page.split('<script>').pop().split('</script>')[0];
const element = () => ({ style: {}, dataset: {}, textContent: '', className: '',
  setAttribute() {}, addEventListener() {}, classList: { add() {}, remove() {}, toggle() {} },
  querySelector: () => element(), querySelectorAll: () => [] });
const listeners = {}, location = { hash: '#/' };
let parts = {}, setting = 'value';
const app = { ...element(), innerHTML: '', querySelector(selector) {
  const key = (selector.match(/^\[data-key="(.+)"\]$/) || [])[1];
  if (key) {
    const input = app.innerHTML.match(new RegExp('<input[^>]*data-key="' + key + '"[^>]*>'))[0];
    return { value: input.match(new RegExp(' ' + setting + '="([^"]*)"'))[1] };
  }
  return parts[selector] = parts[selector] || element();
} };
const window = { scrollTo() {}, addEventListener(name, run) { listeners[name] = run; } };
const document = { getElementById: () => app, createElement: element, querySelectorAll: () => [] };
const module_ = { exports: {} };
new Function('module', 'exports', fs.readFileSync(site + '/finance.js', 'utf8'))(module_, module_.exports);
new Function('window', 'document', 'location', 'Finance', code)(window, document, location, module_.exports);
listeners.load();
const cards = [...app.innerHTML.matchAll(/href="#\/c\/([a-z0-9]+)"/g)].map(m => m[1]);
const problems = {};
for (const card of cards) for (setting of ['value', 'min', 'max']) {
  parts = {}; location.hash = '#/c/' + card;
  let problem = null;
  try {
    listeners.hashchange();
    const answer = parts['[data-r="ans"]'].textContent, formula = parts['[data-r="fnum"]'].textContent;
    if (!answer || !formula || /NaN|undefined/.test(answer + formula)) problem = answer + ' | ' + formula;
  } catch (error) { problem = error.message; }
  if (problem !== null) problems[card + ' at ' + setting] = problem;
}
process.stdout.write(JSON.stringify({ count: cards.length, problems }));
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_every_card_shows_its_answer_and_worked_formula():
    result = subprocess.run(["node", "-e", SCRIPT, str(SITE)], capture_output=True, text=True, check=True)
    opened = json.loads(result.stdout)
    assert opened["count"] > 0
    assert opened["problems"] == {}
