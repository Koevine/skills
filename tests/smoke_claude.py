#!/usr/bin/env python3
"""Local CLI inventory/lifecycle only; isolated config, no model or credentials."""
import argparse
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
from check_package import ROOT, SKILLS, check, digest_files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--old-package', type=Path, required=True)
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    executable = shutil.which('claude')
    assert executable, 'Claude CLI required; no auto-install'
    events = []
    with tempfile.TemporaryDirectory(prefix='koevine-claude-smoke-') as temp:
        t = Path(temp).resolve()
        home, config, work, package = [t/n for n in ('home', 'config', 'work', 'package')]
        for p in (home, config, work):
            p.mkdir()
        shutil.copytree(args.old_package, package, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pyc'))
        env = {k:v for k,v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'TERM', 'SYSTEMROOT')}
        env.update(HOME=str(home), CLAUDE_CONFIG_DIR=str(config), XDG_CONFIG_HOME=str(t/'xdg'),
                   DISABLE_TELEMETRY='1', CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC='1')

        def run(*parts):
            r = subprocess.run([executable, *parts], cwd=work, env=env, capture_output=True, text=True, timeout=30)
            events.append({'command':['claude',*parts], 'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
            assert r.returncode == 0, events[-1]
            return json.loads(r.stdout) if '--json' in parts else r.stdout

        version = run('--version').strip()
        sentinel = config/'skills/unrelated-local/SKILL.md'
        sentinel.parent.mkdir(parents=True)
        sentinel.write_text('---\nname: unrelated-local\ndescription: Isolated sentinel.\n---\nSentinel.\n')
        run('plugin','marketplace','add',str(package))
        run('plugin','install','koevine@koevine-ai','--scope','user','--json')
        old_inventory = run('plugin','details','koevine@koevine-ai')
        old_names = {'koevine','product-discovery','idea-presentation','technical-srs','development-planning'}
        assert set(re.search(r'Skills \(5\)  ([^\n]+)', old_inventory).group(1).split(', ')) == old_names
        old_state = run('plugin','list','--json')
        assert len(old_state) == 1 and old_state[0]['version'] == '0.7.0-draft' and old_state[0]['enabled']
        old_cache = Path(old_state[0]['installPath']).resolve()
        assert old_cache.is_relative_to(config)
        assert digest_files(old_cache/'skills') == digest_files(package/'skills')
        shutil.rmtree(package)
        shutil.copytree(ROOT, package, ignore=shutil.ignore_patterns('.git','__pycache__','*.pyc'))
        run('plugin','marketplace','update','koevine-ai')
        run('plugin','update','koevine@koevine-ai','--scope','user','--json')
        new_inventory = run('plugin','details','koevine@koevine-ai')
        assert set(re.search(r'Skills \(%d\)  ([^\n]+)' % len(SKILLS), new_inventory).group(1).split(', ')) == SKILLS
        new_state = run('plugin','list','--json')
        assert len(new_state) == 1 and new_state[0]['version'] == (ROOT/'VERSION').read_text().strip() and new_state[0]['enabled']
        cache = Path(new_state[0]['installPath']).resolve()
        assert cache.is_relative_to(config)
        check(cache)
        assert digest_files(cache/'skills') == digest_files(package/'skills')
        assert run('plugin','validate',str(package/'.claude-plugin/plugin.json'),'--json')['success']
        assert run('plugin','validate',str(package/'.claude-plugin/marketplace.json'),'--json')['success']
        assert sentinel.exists()
        run('plugin','uninstall','koevine@koevine-ai','--scope','user','--json')
        assert run('plugin','list','--json') == []
        assert sentinel.exists()
        events.append({'sentinel_file_preserved':True, 'current_cache_after_uninstall':cache.exists(), 'old_cache_after_uninstall':old_cache.exists()})
        run('plugin','marketplace','remove','koevine-ai')
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps({'result':'PASS','client':version,'events':events,
        'not_tested':['interactive slash command invocation','model workflow execution','private Git transport','npx runtime']},indent=2)+'\n')
    print(f'PASS: Claude local lifecycle; evidence: {args.report}')


if __name__ == '__main__':
    main()
