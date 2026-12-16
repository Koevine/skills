#!/usr/bin/env python3
"""Local Codex packaging lifecycle only. No AI sessions, network, auth or user config.

Uses an isolated HOME and CODEX_HOME and a copied package in tempfile storage.
Writes evidence to --report. Does not prove private Git auth, user-session UI or model invocation.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from check_package import ROOT, SKILLS, check, digest_files
from list_codex_skills import list_skills


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--old-package', type=Path, help='Verified 0.7.0-draft checkout for naming migration')
    args = parser.parse_args()
    executable = shutil.which('codex')
    assert executable, 'Codex CLI is required; no automatic installation'
    events = []
    with tempfile.TemporaryDirectory(prefix='koevine-codex-smoke-') as temp:
        t = Path(temp).resolve()
        home, codex_home, work, package = [t / name for name in ('home', 'codex-home', 'work', 'package')]
        for p in (home, codex_home, work):
            p.mkdir()
        shutil.copytree(args.old_package or ROOT, package, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pyc'))
        env = {k: v for k, v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'TERM', 'SYSTEMROOT')}
        env.update(HOME=str(home), CODEX_HOME=str(codex_home), XDG_CONFIG_HOME=str(t/'config'),
                   XDG_CACHE_HOME=str(t/'cache'), XDG_DATA_HOME=str(t/'data'))

        def run(*parts, expected=0):
            result = subprocess.run([executable, *parts], cwd=work, env=env,
                                    capture_output=True, text=True, timeout=30)
            events.append({'command': ['codex', *parts], 'returncode': result.returncode,
                           'stdout': result.stdout, 'stderr': result.stderr})
            assert result.returncode == expected, events[-1]
            return json.loads(result.stdout) if '--json' in parts and result.stdout else result.stdout

        version = run('--version').strip()
        run('plugin', 'marketplace', 'add', str(package), '--json')
        installed = run('plugin', 'add', 'koevine@koevine-ai', '--json')
        cache = Path(installed['installedPath']).resolve()
        assert cache.is_relative_to(codex_home)
        unrelated = work / '.agents/skills/unrelated-local'
        unrelated.mkdir(parents=True)
        (unrelated / 'SKILL.md').write_text('---\nname: unrelated-local\ndescription: Isolated lifecycle sentinel.\n---\nSentinel.\n')
        if args.old_package:
            old_names = {'koevine', 'product-discovery', 'idea-presentation', 'technical-srs', 'development-planning'}
            old_discovery = list_skills(executable, env, work)
            old_rows = old_discovery['result']['data'][0]
            assert old_rows['errors'] == [], old_rows
            assert {s['name'] for s in old_rows['skills'] if s.get('pluginId') == 'koevine@koevine-ai'} == {'koevine:'+n for n in old_names}
            assert digest_files(cache/'skills') == digest_files(package/'skills')
            assert any(s['name'] == 'unrelated-local' for s in old_rows['skills'])
            old_cache = cache
            shutil.rmtree(package)
            shutil.copytree(ROOT, package, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pyc'))
            installed = run('plugin', 'add', 'koevine@koevine-ai', '--json')
            cache = Path(installed['installedPath']).resolve()
            assert cache.is_relative_to(codex_home)
            if cache != old_cache:
                assert not old_cache.exists(), f'Stale old version cache: {old_cache}'
            events.append({'old_to_new_discovery': old_discovery, 'old_version': '0.7.0-draft', 'new_version': installed['version']})
        initial_check = check(cache)
        discovery = list_skills(executable, env, work)
        rows = discovery['result']['data'][0]
        assert rows['errors'] == [], rows['errors']
        bundled = [s for s in rows['skills'] if s.get('pluginId') == 'koevine@koevine-ai']
        assert {s['name'] for s in bundled} == {'koevine:'+name for name in SKILLS}, discovery
        assert len(bundled) == len(SKILLS) and all(s['enabled'] for s in bundled)
        assert any(s['name'] == 'unrelated-local' for s in rows['skills'])
        assert not any(s['name'] in {'koevine:technical-srs', 'koevine:development-planning', 'koevine:idea-presentation'} for s in rows['skills'])
        assert all(Path(s['path']).is_relative_to(cache) for s in bundled)
        events.append({'read_only_skills_list': discovery})
        assert digest_files(cache/'skills') == digest_files(package/'skills')
        state = run('plugin', 'list', '--marketplace', 'koevine-ai', '--json')
        assert len(state['installed']) == 1 and state['installed'][0]['enabled'] is True
        run('plugin', 'add', 'koevine@koevine-ai', '--json')
        # Update only this disposable fixture's manifests and version, never the source package.
        for p in (package/'plugin.json', package/'.claude-plugin/plugin.json'):
            manifest = json.loads(p.read_text())
            manifest['version'] = '0.7.2-smoke'
            p.write_text(json.dumps(manifest))
        (package/'VERSION').write_text('0.7.2-smoke\n')
        updated = run('plugin', 'add', 'koevine@koevine-ai', '--json')
        assert updated['version'] == '0.7.2-smoke'
        assert check(Path(updated['installedPath']))['version'] == '0.7.2-smoke'
        run('plugin', 'remove', 'koevine@koevine-ai', '--json')
        assert not Path(updated['installedPath']).exists()
        assert run('plugin', 'list', '--marketplace', 'koevine-ai', '--json')['installed'] == []
        after_removal = list_skills(executable, env, work)['result']['data'][0]
        assert not any(s.get('pluginId') == 'koevine@koevine-ai' for s in after_removal['skills'])
        assert any(s['name'] == 'unrelated-local' for s in after_removal['skills'])
        events.append({'post_removal_skills': after_removal})
        run('plugin', 'marketplace', 'remove', 'koevine-ai', '--json')
        assert run('plugin', 'marketplace', 'list', '--json')['marketplaces'] == []
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps({'result':'PASS','client':version,'initial_cache':initial_check,
        'old_to_new_migration': bool(args.old_package),
        'coverage':['isolated local-root registration','installation','eight packaged skills',
                    'read-only app-server discovery of eight enabled cached skills',
                    'all skill byte hashes','registry sibling paths','repeat add',
                    'local version update','uninstall/cache removal','catalog removal'],
        'not_tested':['model invocation','session skill picker','private Git fetch/auth',
                      'remote marketplace upgrade','Claude runtime','npx runtime'],
        'events': events}, indent=2)+'\n')
    print(f'PASS: isolated Codex lifecycle; evidence: {args.report}')


if __name__ == '__main__':
    main()
