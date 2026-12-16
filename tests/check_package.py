#!/usr/bin/env python3
"""Offline package contract, source-integrity and reference checks (stdlib only)."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
HISTORICAL_SKILLS = {'koevine', 'product-discovery', 'presentation', 'technical-document', 'plan'}
ADDED_SKILLS = {'development', 'software-engineering', 'device-simulation'}
SKILLS = HISTORICAL_SKILLS | ADDED_SKILLS


def digest_files(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}



def development_baseline(root, path, content):
    """Recover exact 0.7.3 bytes: registering `development` edits the router, registry, plan guidance and two companion instructions."""
    record = json.loads((root / 'tests/development-integrity.json').read_text())
    assert record['baseline_commit'] == 'fd208ffb8d765414bba1e99bf79009340bc1bd54'
    assert record['baseline_tree'] == 'b5fda585b27bc3ad7c1499d088f541a2b7178690'
    assert set(record['files']) == {'koevine/SKILL.md', 'koevine/references/skill-registry.yaml', 'plan/SKILL.md',
                                   'presentation/SKILL.md', 'product-discovery/references/handoff.md',
                                   'koevine/agents/openai.yaml', 'product-discovery/SKILL.md',
                                   'product-discovery/references/method.md'}
    revision = record['files'].get(path)
    if revision is None:
        return content
    assert hashlib.sha256(content).hexdigest() == revision['current_sha256'], f'Development revision drift: {path}'
    text = content.decode('utf-8')
    for edit in reversed(revision['edits']):
        assert edit['after'] and text.count(edit['after']) == 1, path
        text = text.replace(edit['after'], edit['before'], 1)
    baseline = text.encode('utf-8')
    assert hashlib.sha256(baseline).hexdigest() == revision['baseline_sha256'], path
    blob = b'blob ' + str(len(baseline)).encode() + b'\0' + baseline
    assert hashlib.sha1(blob).hexdigest() == revision['baseline_git_blob'], path
    return baseline


def added_skills_check(root):
    """New skills, and Codex UI metadata added to historical skills, postdate every historical record, so they are pinned by their own hashes."""
    expected = json.loads((root / 'tests/development-integrity.json').read_text())['added_files']
    actual = {p: h for p, h in digest_files(root / 'skills').items() if p.split('/', 1)[0] in ADDED_SKILLS or p in expected}
    assert actual == expected, 'Added skill drift'
    return len(actual)


def change_request_baseline(root, path, content):
    """Recover exact 0.7.2 bytes before applying unchanged historical checks."""
    content = development_baseline(root, path, content)
    record = json.loads((root / 'tests/change-request-integrity.json').read_text())
    assert record['baseline_commit'] == '0482c7b94c1c63652146394174131f5ca5c20f46'
    assert record['baseline_tree'] == '499167a553db44d3b3f4f370197592948a2a1288'
    assert set(record['files']) == {'koevine/SKILL.md', 'plan/SKILL.md', 'plan/references/plan-contract.md'}
    revision = record['files'].get(path)
    if revision is None:
        return content
    assert hashlib.sha256(content).hexdigest() == revision['current_sha256'], f'Change-request revision drift: {path}'
    text = content.decode('utf-8')
    for edit in reversed(revision['edits']):
        assert edit['after'] and text.count(edit['after']) == 1, path
        text = text.replace(edit['after'], edit['before'], 1)
    baseline = text.encode('utf-8')
    assert hashlib.sha256(baseline).hexdigest() == revision['baseline_sha256'], path
    blob = b'blob ' + str(len(baseline)).encode() + b'\0' + baseline
    assert hashlib.sha1(blob).hexdigest() == revision['baseline_git_blob'], path
    return baseline


def workflow_baseline(root, path, content):
    """Check the reviewed revision, then recover exact main bytes for historical checks."""
    content = change_request_baseline(root, path, content)
    record = json.loads((root / 'tests/workflow-gate-integrity.json').read_text())
    assert record['baseline_commit'] == '00bb786e89adab36c750891193b59574006438e4'
    assert record['baseline_tree'] == 'd82b09b75208b5167469c49bee6118f220ecaa11'
    assert set(record['files']) == {name + '/SKILL.md' for name in HISTORICAL_SKILLS}
    revision = record['files'].get(path)
    if revision is None:
        return content
    assert hashlib.sha256(content).hexdigest() == revision['current_sha256'], f'Workflow revision drift: {path}'
    text = content.decode('utf-8')
    for edit in reversed(revision['edits']):
        assert edit['after'] and text.count(edit['after']) == 1, path
        text = text.replace(edit['after'], edit['before'], 1)
    baseline = text.encode('utf-8')
    assert hashlib.sha256(baseline).hexdigest() == revision['baseline_sha256'], path
    blob = b'blob ' + str(len(baseline)).encode() + b'\0' + baseline
    assert hashlib.sha1(blob).hexdigest() == revision['baseline_git_blob'], path
    return baseline


def pre_rename_check(root, external=None):
    record = json.loads((root / 'tests/pre-rename-integrity.json').read_text())
    mapping = record['path_mapping']
    assert set(mapping.values()) == HISTORICAL_SKILLS
    assert record['commit'] == '4895c3c08c8c782d56be13778990c662ef9b9c7b'
    assert record['tree'] == 'd3d9cd6d7f7db58edda8e2b5dfa270e3b82a4e05'
    expected_paths = set()
    normalized = {}
    for old_path, expected_hash in record['sha256'].items():
        old_name, relative = old_path.split('/', 1)
        path = mapping[old_name] + '/' + relative
        expected_paths.add(path)
        content = workflow_baseline(root, path, (root / 'skills' / path).read_bytes())
        rules = record['replacements'].get(path, [])
        if rules:
            text = content.decode('utf-8')
            for rule in reversed(rules):
                assert rule['new'] and text.count(rule['new']) == rule['count'], path
                text = text.replace(rule['new'], rule['old'])
            content = text.encode('utf-8')
        assert hashlib.sha256(content).hexdigest() == expected_hash, f'Pre-rename drift: {path}'
        normalized.setdefault(old_name, {})[relative] = expected_hash
        if external:
            assert hashlib.sha256((external / 'skills' / old_path).read_bytes()).hexdigest() == expected_hash
    added = json.loads((root / 'tests/development-integrity.json').read_text())['added_files']
    assert {p for p in digest_files(root / 'skills') if p.split('/', 1)[0] not in ADDED_SKILLS and p not in added} == expected_paths
    assert set(record['replacements']) <= expected_paths
    return normalized


def check(root=ROOT, baseline=None, pre_rename=None):
    portable = json.loads((root / 'plugin.json').read_text())
    claude = json.loads((root / '.claude-plugin/plugin.json').read_text())
    assert portable['$schema'] == 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
    assert {k: v for k, v in portable.items() if k != '$schema'} == claude
    assert portable['name'] == 'koevine'
    assert portable['version'] == (root / 'VERSION').read_text().strip()
    assert re.fullmatch(r'\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?', portable['version'])
    assert set(portable) == {'$schema', 'name', 'version', 'description', 'author', 'repository', 'dependencies'}
    assert portable['author'] == {'name': 'Koevine'}
    for path in ('hooks', 'mcp.json', '.mcp.json', 'package.json', 'setup.py'):
        assert not (root / path).exists(), f'Unexpected executable installation surface: {path}'
    assert not (root / 'SKILL.md').exists(), 'Root skill would shadow companion discovery'
    native = json.loads((root / '.agents/plugins/marketplace.json').read_text())
    other = json.loads((root / '.claude-plugin/marketplace.json').read_text())
    assert native['name'] == other['name'] == 'koevine-ai'
    # Codex has no plugin dependencies, so its catalog also lists the companions the Claude manifest
    # depends on, each sourced from its official repository and installed explicitly.
    assert len(other['plugins']) == 1
    companions = {'frontend-design': ('https://github.com/anthropics/claude-plugins-official.git', 'plugins/frontend-design'),
                  'backend-development': ('https://github.com/wshobson/agents.git', 'plugins/backend-development'),
                  'ponytail': ('https://github.com/DietrichGebert/ponytail.git', None)}
    assert {d['name'] for d in portable['dependencies']} == set(companions)
    assert [p['name'] for p in native['plugins'][1:]] == list(companions)
    for entry in native['plugins'][1:]:
        url, path = companions[entry['name']]
        expected = {'source': 'url', 'url': url, 'ref': 'main'}
        if path:
            expected['path'] = path
        assert entry['source'] == expected, entry['name']
        assert entry['policy'] == {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'}
    assert native['plugins'][0]['name'] == other['plugins'][0]['name'] == 'koevine'
    assert native['plugins'][0]['source'] == {'source': 'local', 'path': './'}
    assert other['plugins'][0]['source'] == '.'
    assert native['plugins'][0]['policy'] == {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'}
    assert native['plugins'][0]['category'] == 'Productivity'
    files = list((root / 'skills').glob('*/SKILL.md'))
    assert {p.parent.name for p in files} == SKILLS
    assert len(list((root / 'skills').rglob('SKILL.md'))) == len(SKILLS)
    for p in files:
        text = p.read_text()
        assert text.startswith('---\n')
        frontmatter = text.split('---', 2)[1]
        assert re.search(r'^name:\s*' + re.escape(p.parent.name) + r'\s*$', frontmatter, re.M)
        assert re.search(r'^description:', frontmatter, re.M)
    registry = (root / 'skills/koevine/references/skill-registry.yaml').read_text()
    names = set(re.findall(r'^  - skill_name: (\S+)', registry, re.M))
    assert names == SKILLS - {'koevine'}
    paths = re.findall(r'^    bundle_relative_skill: (\S+)', registry, re.M)
    assert len(paths) == len(SKILLS) - 1
    for path in paths:
        target = (root / 'skills/koevine' / path).resolve()
        assert target.is_relative_to((root / 'skills').resolve()) and target.is_file()
    for p in (root / 'skills').rglob('*'):
        assert not p.is_symlink(), f'Unexpected source symlink: {p}'
        assert '__pycache__' not in p.parts and p.suffix != '.pyc'
    normalized = pre_rename_check(root, pre_rename)
    added_files = added_skills_check(root)
    mapping = json.loads((root / 'tests/pre-rename-integrity.json').read_text())['path_mapping']
    for p in (root / 'skills').rglob('*.md'):
        text = p.read_text()
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in link or link.startswith('#'):
                continue
            target = (p.parent / link.split('#', 1)[0]).resolve()
            assert target.is_relative_to((root / 'skills').resolve()) and target.is_file(), (p, link)
        scrubbed = text.replace('urn:development-planning:plan:1.0.0', '')
        assert not any(name in scrubbed for name in ('technical-srs', 'development-planning', 'idea-presentation')), p
    expected = json.loads((root / 'tests/canonical-sha256.json').read_text())
    allowed_planner_changes = {'SKILL.md', 'references/plan-contract.md'}
    modified = []
    for name in set(mapping) - {'koevine'}:
        actual = normalized[name]
        assert set(actual) == set(expected[name]), f'Unexpected files: {name}'
        if name == 'development-planning':
            changed = {p for p in actual if actual[p] != expected[name][p]}
            assert changed <= allowed_planner_changes, f'Unapproved planner drift: {changed}'
            modified.extend('plan/'+p for p in sorted(changed))
        else:
            assert actual == expected[name], f'Protected canonical drift: {name}'
        if baseline:
            assert digest_files(baseline / 'skills' / name) == expected[name]
    return {'skills': sorted(SKILLS), 'baseline_authored_files': sum(map(len, expected.values())),
            'protected_companion_files': sum(len(v) for n,v in expected.items() if n != 'development-planning'),
            'scoped_planner_changes': modified,
            'historical_baseline_verified_files': sum(map(len, normalized.values())),
            'workflow_revised_entrypoints': 5, 'historical_files_unchanged': sum(map(len, normalized.values())) - 5,
            'change_request_revised_files': 3, 'development_revised_files': 5, 'added_skill_files': added_files,
            'registry_targets': len(SKILLS) - 1, 'version': portable['version'], 'result': 'PASS'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--baseline', type=Path)
    parser.add_argument('--pre-rename', type=Path)
    args = parser.parse_args()
    print(json.dumps(check(baseline=args.baseline, pre_rename=args.pre_rename), indent=2))
