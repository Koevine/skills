"""Read-only app-server skills/list; no thread, turn, model, app or auth methods.
Protocol: https://learn.chatgpt.com/docs/app-server (initialize + skills/list).
Caller must provide a disposable isolated environment and working directory.
"""
import json
import queue
import subprocess
import threading


def list_skills(executable, env, work):
    process = subprocess.Popen([executable, 'app-server', '--stdio'], cwd=work, env=env,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, text=True)
    messages = queue.Queue()
    stderr = []
    def read_stdout():
        for line in process.stdout:
            messages.put(json.loads(line))
    def read_stderr():
        for line in process.stderr:
            stderr.append(line)
    threading.Thread(target=read_stdout, daemon=True).start()
    threading.Thread(target=read_stderr, daemon=True).start()
    def send(message):
        process.stdin.write(json.dumps(message)+'\n')
        process.stdin.flush()
    def wait(identifier):
        while True:
            message = messages.get(timeout=30)
            if message.get('id') == identifier:
                assert 'error' not in message, message
                return message['result']
    try:
        send({'id':0,'method':'initialize','params':{'clientInfo':{'name':'koevine_package_test','version':'0.1.0'}}})
        wait(0)
        send({'method':'initialized','params':{}})
        send({'id':1,'method':'skills/list','params':{'cwds':[str(work)],'forceReload':True}})
        result = wait(1)
        return {'result':result,'stderr':''.join(stderr)}
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
