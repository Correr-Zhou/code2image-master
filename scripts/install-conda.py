#!/usr/bin/env python3
"""Install one explicit, owned code2image Conda prefix. No global installs."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import signal
import subprocess
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
_resource_spec = importlib.util.spec_from_file_location('_code2image_resources', ROOT/'scripts/conda/resources.py')
resources = importlib.util.module_from_spec(_resource_spec)
_resource_spec.loader.exec_module(resources)
DECLARATIONS = ROOT / 'setup/full'
DECLARED_FILES = ['environment.json', 'package.json', 'package-lock.json', 'requirements.txt', 'node/package.json', 'node/package-lock.json']
CHANNEL = 'https://conda.anaconda.org/conda-forge'

class InstallError(Exception):
    def __init__(self, code, message, exit_code=2):
        self.code, self.message, self.exit_code = code, message, exit_code

def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def hashes():
    return {name: sha(DECLARATIONS / name) for name in DECLARED_FILES} | {
        'runtime/package-lock.json': sha(ROOT / 'runtime/package-lock.json'),
        'runtime-sources': hashlib.sha256(json.dumps(resources.runtime_hashes(ROOT),sort_keys=True).encode()).hexdigest(),
        'runtime/package.json': sha(ROOT / 'runtime/package.json'),
        'installer': sha(Path(__file__)), 'python-probe': sha(ROOT/'scripts/conda/probe.py'), 'node-probe': sha(ROOT/'scripts/conda/probe.mjs')} | {
        'resource:'+name: digest for name,digest in resources.resource_hashes(ROOT).items()}

def executable(selected):
    found = shutil.which(selected)
    if not found:
        raise InstallError('CONDA_MISSING', 'Install Conda first or select its existing executable with --conda; no environment was created')
    return str(Path(found).absolute())

def paths(prefix):
    if os.name == 'nt':
        raise InstallError('PLATFORM_UNSUPPORTED', 'This installer requires a POSIX Conda layout')
    return {'python': str(prefix/'bin/python'), 'node': str(prefix/'bin/node'), 'npm': str(prefix/'bin/npm'),
            'dependencyRoot': str(prefix/'code2image/vendor'), 'runtime': str(prefix/'code2image/runtime/dist/cli.js')}

class Commands:
    def __init__(self, state, env):
        self.state, self.env, self.count = state, env, 0
        self.termination_failed = False
    def terminate(self, child):
        # Leader exit does not end ownership of its session's process group.
        self.termination_failed = True
        handlers = {sig: signal.signal(sig, signal.SIG_IGN) for sig in (signal.SIGINT, signal.SIGTERM)}
        def send(sig):
            try: os.killpg(child.pid, sig)
            except ProcessLookupError: pass
        def active():
            child.poll() # Reap the leader, independently of surviving descendants.
            try: os.killpg(child.pid, 0)
            except ProcessLookupError: return False
            if sys.platform == 'linux':
                # Zombies have no remaining activity, even when container init has not reaped them.
                for entry in Path('/proc').iterdir():
                    if not entry.name.isdigit(): continue
                    try: contents = (entry/'stat').read_text()
                    except (FileNotFoundError, ProcessLookupError): continue
                    fields = contents[contents.rfind(')')+2:].split()
                    if int(fields[2]) == child.pid and fields[0] not in ('Z', 'X', 'x'): return True
                return False
            return True
        try:
            send(signal.SIGTERM)
            deadline = time.monotonic() + 3
            while active() and time.monotonic() < deadline: time.sleep(.02)
            if active():
                send(signal.SIGKILL)
                deadline = time.monotonic() + 1
                while active() and time.monotonic() < deadline: time.sleep(.02)
            if active(): raise InstallError('COMMAND_TERMINATION_FAILED', 'Owned process group remains after SIGKILL; writer lock retained', 1)
            child.wait()
            self.termination_failed = False
        except OSError:
            raise InstallError('COMMAND_TERMINATION_FAILED', 'Cannot verify owned process-group termination; writer lock retained', 1)
        finally:
            for sig, handler in handlers.items(): signal.signal(sig, handler)
    def run(self, argv, cwd, timeout=600):
        self.count += 1; started = time.monotonic()
        log = self.state / 'logs' / ('%03d.log' % self.count)
        log.parent.mkdir(parents=True, exist_ok=True)
        exit_code = None
        stderr_log = log.with_suffix('.stderr')
        with log.open('wb') as output, stderr_log.open('wb') as diagnostic:
            child = subprocess.Popen(argv, cwd=cwd, env=self.env, stdout=output, stderr=diagnostic, start_new_session=True)
            try:
                exit_code = child.wait(timeout=timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                self.terminate(child)
                raise InstallError('COMMAND_CANCELLED', 'Command timed out or was cancelled; inspect '+str(log), 1)
            finally:
                with (self.state/'commands.jsonl').open('a') as record:
                    record.write(json.dumps({'argv': argv, 'cwd': str(cwd), 'exit': child.returncode, 'elapsedSeconds': round(time.monotonic()-started,3), 'logPath': str(log), 'stderrLogPath': str(stderr_log)})+'\n')
        if exit_code:
            raise InstallError('COMMAND_FAILED', 'Command failed with exit '+str(exit_code)+'; inspect '+str(log)+' and '+str(stderr_log), 1)
        if log.stat().st_size > 2*1024*1024:
            return '' # Routine command output is never dumped to the terminal.
        return log.read_text(errors='replace').strip()

def owned_env(prefix, state):
    # Conda writes only the selected prefix and owned caches. Ignore installer-sensitive
    # inherited pip/npm settings; retain ordinary network/proxy settings.
    config = state / 'generated-config'; config.mkdir(exist_ok=True)
    userconfig, globalconfig = config / 'npm-user.npmrc', config / 'npm-global.npmrc'
    for file in [userconfig, globalconfig]:
        if not file.exists(): file.write_text('')
        elif file.read_bytes(): raise InstallError('CONFIG_CHANGED', 'Owned generated npm configuration changed; preserved; choose a new prefix', 1)
    env = {k:v for k,v in os.environ.items()
           if not k.upper().startswith(('PIP_', 'NPM_CONFIG_', 'CONDA_PREFIX', 'CONDA_STACKED_'))
           and k.upper() not in {'CONDA_SHLVL', 'CONDA_DEFAULT_ENV', 'CONDA_PROMPT_MODIFIER'}}
    env.update({'PATH': str(prefix/'bin')+os.pathsep+os.environ.get('PATH',''),
                'CONDA_PKGS_DIRS': str(state/'pkgs'), 'CONDA_REGISTER_ENVS': 'false', 'CONDA_SHLVL': '0',
                'XDG_CACHE_HOME': str(state/'cache'), 'MPLCONFIGDIR': str(state/'cache/matplotlib'),
                'PYTHONDONTWRITEBYTECODE': '1', 'PIP_CONFIG_FILE': os.devnull, 'PIP_DISABLE_PIP_VERSION_CHECK':'1',
                'PIP_INDEX_URL': os.environ.get('CODE2IMAGE_PIP_INDEX_URL','https://pypi.org/simple'), 'PIP_USER':'false',
                'npm_config_userconfig': str(userconfig), 'npm_config_globalconfig': str(globalconfig),
                'npm_config_cache': str(state/'npm-cache'), 'PLAYWRIGHT_BROWSERS_PATH': str(prefix/'code2image/browsers')})
    return env

def probe(commands, prefix, actual, declared):
    py, node, npm, vendor = actual['python'], actual['node'], actual['npm'], Path(actual['dependencyRoot'])
    python_version=commands.run([py,'-B','-c','import platform;print(platform.python_version())'],prefix)
    node_version=commands.run([node,'-p','process.versions.node'],prefix)
    npm_version=commands.run([node,npm,'--version','--logs-max=0'],prefix)
    browser_version=commands.run([actual['browser'],'--version'],prefix)
    if not python_version.startswith('3.12.') or not node_version.startswith('22.'):
        raise InstallError('RUNTIME_MISMATCH','Bundle requires Python3.12 and Node22; select a new prefix',1)
    if {name:sha(vendor/name) for name in DECLARED_FILES} != {name:declared[name] for name in DECLARED_FILES}:
        raise InstallError('DECLARATION_MISMATCH','Installed declarations changed; select a new prefix',1)
    expected_resources={name.removeprefix('resource:'): digest for name,digest in declared.items() if name.startswith('resource:')}
    if resources.resource_hashes(prefix/'code2image') != expected_resources:
        raise InstallError('RESOURCE_MISMATCH','Installed reference resources changed; preserved; select a new prefix',1)
    commands.run([py,'-B','-m','pip','check'],prefix)
    code="import importlib.metadata as m,json,sys; expected=dict(l.strip().split('==') for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')); observed={n:m.version(n) for n in expected}; assert observed==expected; print(json.dumps(observed))"
    python_packages=json.loads(commands.run([py,'-B','-c',code,str(vendor/'requirements.txt')],prefix))
    # Validate all pinned lock packages for this platform, including native optional packages.
    code="const fs=require('fs');const lock=require('./package-lock.json');let observed={};for(const [p,v] of Object.entries(lock.packages)){if(!p||(v.os&&!v.os.includes(process.platform))||(v.cpu&&!v.cpu.includes(process.arch)))continue;let a;try{a=JSON.parse(fs.readFileSync(p+'/package.json'))}catch(e){if(v.optional&&e.code==='ENOENT')continue;throw e}if(a.version!==v.version)throw Error('Pinned npm package mismatch: '+p);observed[p]=a.version}console.log(JSON.stringify(observed))"
    npm_packages=json.loads(commands.run([node,'-e',code],vendor))
    out=prefix/'code2image/probes'
    python_drawing=json.loads(commands.run([py,'-B',str(prefix/'code2image/probe.py'),str(out),str(prefix/'code2image/fonts/ready.json')],vendor))
    node_drawing=json.loads(commands.run([node,str(vendor/'probe.mjs'),actual['browser'],str(out)],vendor))
    commands.run([node,actual['runtime'],'--help'],vendor)
    return {'python':python_version,'node':node_version,'npm':npm_version,'browser':browser_version}, {'python':python_packages,'npm':npm_packages}, {'pythonDrawing':python_drawing,'nodeBrowserDrawing':node_drawing,'runtime':'passed'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix',required=True); parser.add_argument('--conda',default='conda')
    group=parser.add_mutually_exclusive_group(); group.add_argument('--browser'); group.add_argument('--allow-large',choices=['chromium'])
    parser.add_argument('--dry-run',action='store_true'); args=parser.parse_args()
    prefix=Path(args.prefix).absolute(); state=Path(str(prefix)+'.code2image-state'); lock=Path(str(prefix)+'.code2image-lock')
    started=time.monotonic(); token=None; commands=None; cancelled=False
    def cancel(signum, frame):
        nonlocal cancelled
        if not cancelled:
            cancelled=True
            raise KeyboardInterrupt()
    handlers={sig:signal.signal(sig,cancel) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        conda=executable(args.conda); actual=paths(prefix)
        create=[conda,'create','--yes','--json','--prefix',str(prefix),'--no-default-packages','--override-channels','--channel',CHANNEL,'python=3.12','nodejs=22','pip']
        browser=args.browser
        if browser: browser=str(Path(browser).absolute())
        action={'program':'chromium','permission':'chromium','source':'https://cdn.playwright.dev/','destination':str(prefix/'code2image/browsers'),
                'command':[actual['node'],str(Path(actual['dependencyRoot'])/'node_modules/playwright-core/cli.js'),'install','chromium'],
                'env':{'PLAYWRIGHT_BROWSERS_PATH':str(prefix/'code2image/browsers')}}
        if args.dry_run:
            print(json.dumps({'schemaVersion':1,'status':'plan','prefix':str(prefix),'state':str(state),'commands':[create],
                              'declarations':hashes(),'condaConstraints':{'python':'3.12','node':'22','channel':CHANNEL,'builds':'resolved at install'},
                              'pythonIndex':os.environ.get('CODE2IMAGE_PIP_INDEX_URL','https://pypi.org/simple'),
                              'browser':browser,'actions':[] if browser else [action], 'environmentCreated':False,
                              'fonts':[{'id':f['id'],'family':f['family'],'bytes':f['font'].get('bytes'),'source':f['font']['url']} for f in json.loads((ROOT/'fonts/manifest.json').read_text())['fonts'] if f['defaultInstall']]})); return 0
        if os.path.lexists(lock): raise InstallError('PREFIX_BUSY','Writer lock exists: '+str(lock)+'; inspect owner and retry; no locks are removed automatically')
        completed=prefix/'code2image/bundle.json'
        if os.path.lexists(prefix):
            try:
                receipt=json.loads(completed.read_text()); owner=json.loads((state/'owner.json').read_text())
                if prefix.is_symlink() or owner['manager']!='code2image-conda' or receipt['kind']!='code2image-conda-bundle' or receipt['schemaVersion']!=1 or receipt['status']!='ready' or receipt['prefix']!=str(prefix): raise ValueError()
            except (OSError,ValueError,KeyError): raise InstallError('PREFIX_EXISTS','Existing foreign or incomplete prefix is preserved; inspect it and choose a new --prefix')
            if receipt['declarations']!=hashes(): raise InstallError('BUNDLE_VERSION_MISMATCH','Completed bundle belongs to a different declaration/runtime build; preserved; select a new prefix')
            if browser and browser!=receipt['paths']['browser']: raise InstallError('BUNDLE_BROWSER_MISMATCH','Completed bundle has another browser path; preserved; choose a new prefix')
            lock.mkdir(); token=str(uuid.uuid4()); (lock/'owner.json').write_text(json.dumps({'token':token,'pid':os.getpid()}))
            # Reverification adds owned logs and refreshes owned drawing probes; no package changes.
            commands=Commands(state,owned_env(prefix,state)); commands.count=len(list((state/'logs').glob('*.log')))
            observed, packages, checks=probe(commands,prefix,receipt['paths'],receipt['declarations'])
            if observed!=receipt['versions'] or packages!=receipt['packages']: raise InstallError('BUNDLE_CHANGED','Completed bundle actual versions changed; preserved; choose a new prefix',1)
            print(json.dumps({'schemaVersion':1,'status':'ready','source':'existing','receipt':str(completed),'versions':observed,'elapsedSeconds':round(time.monotonic()-started,3)})); return 0
        if os.path.lexists(state): raise InstallError('PREFIX_EXISTS','Prior incomplete installation state is preserved; inspect diagnostics and choose a new prefix')
        if not browser and not args.allow_large:
            print(json.dumps({'schemaVersion':1,'status':'needs-confirmation','actions':[action],'environmentCreated':False}));return 2
        # Check literal existing browser without launching an installer/download.
        if browser and not os.access(browser,os.X_OK): raise InstallError('BROWSER_MISSING','Selected browser executable is unavailable; no prefix created')
        prefix.parent.mkdir(parents=True,exist_ok=True)
        try: lock.mkdir()
        except FileExistsError: raise InstallError('PREFIX_BUSY','Another writer holds '+str(lock))
        token=str(uuid.uuid4()); ownership={'manager':'code2image-conda','token':token,'pid':os.getpid(),'prefix':str(prefix),'started':time.time()}
        (lock/'owner.json').write_text(json.dumps(ownership)); state.mkdir(); (state/'owner.json').write_text(json.dumps(ownership))
        env=owned_env(prefix,state); commands=Commands(state,env)
        conda_version=commands.run([conda,'--version'],ROOT)
        commands.run(create,ROOT,1800)
        vendor=Path(actual['dependencyRoot']); vendor.mkdir(parents=True)
        for name in DECLARED_FILES:
            destination = vendor/name; destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(DECLARATIONS/name,destination)
        commands.run([actual['node'],actual['npm'],'ci','--ignore-scripts','--no-audit','--no-fund','--global=false','--prefix',str(vendor),'--cache',str(state/'npm-cache')],vendor)
        commands.run([actual['python'],'-B','-m','pip','install','--no-deps','--only-binary=:all:','--no-cache-dir','--no-user','--prefix',str(prefix),'-r',str(vendor/'requirements.txt')],vendor)
        runtime=prefix/'code2image/runtime'; runtime.mkdir()
        resources.copy_runtime(ROOT,runtime)
        resources.copy_resources(ROOT,prefix/'code2image')
        commands.run([actual['node'],actual['npm'],'ci','--ignore-scripts','--no-audit','--no-fund','--global=false','--prefix',str(runtime),'--cache',str(state/'npm-cache')],runtime)
        commands.run([actual['node'],actual['npm'],'run','build'],runtime)
        shutil.copyfile(ROOT/'scripts/conda/probe.py',prefix/'code2image/probe.py'); shutil.copyfile(ROOT/'scripts/conda/probe.mjs',vendor/'probe.mjs')
        if not browser:
            commands.run(action['command'],vendor,1800)
            code="console.log(require('playwright-core').chromium.executablePath())"
            browser=commands.run([actual['node'],'-e',code],vendor)
        actual['browser']=browser
        fonts=json.loads(commands.run([actual['python'],'-B',str(prefix/'code2image/scripts/conda/resources.py'),'prepare-fonts',
            '--root',str(ROOT),'--to',str(prefix/'code2image'),'--cache-root',str(state/'font-cache')],prefix))
        declared=hashes(); observed,packages,checks=probe(commands,prefix,actual,declared)
        # Official environment-scoped Conda activation metadata; no shell hooks/profile edits.
        commands.run([conda,'env','config','vars','set','--prefix',str(prefix),'CODE2IMAGE_BUNDLE='+str(completed)],ROOT)
        receipt={'schemaVersion':1,'kind':'code2image-conda-bundle','status':'ready','prefix':str(prefix),'paths':actual,'versions':observed,'declarations':declared,'packages':packages,'fonts':fonts,
                 'provenance':{'conda':conda,'condaVersion':conda_version,'condaRollbackOverride':env.get('CONDA_ROLLBACK_ENABLED'),'channel':CHANNEL,'pythonConstraint':'3.12','nodeConstraint':'22',
                               'platform':platform.platform(),'machine':platform.machine(),'pythonIndex':env['PIP_INDEX_URL'],'npmSource':'declared lock resolved URLs','browser':'existing' if args.browser else 'downloaded',
                               'lifecycleScripts':'disabled','commands':str(state/'commands.jsonl'),'logs':str(state/'logs')},'checks':checks,'elapsedSeconds':round(time.monotonic()-started,3)}
        with completed.open('x') as file: json.dump(receipt,file,indent=2);file.write('\n')
        print(json.dumps({'schemaVersion':1,'status':'ready','source':'installed','receipt':str(completed),'versions':observed,'elapsedSeconds':receipt['elapsedSeconds']}));return 0
    except InstallError as error:
        print(json.dumps({'schemaVersion':1,'status':'failed','error':{'code':error.code,'message':error.message},'elapsedSeconds':round(time.monotonic()-started,3)}));return error.exit_code
    except KeyboardInterrupt:
        print(json.dumps({'schemaVersion':1,'status':'failed','error':{'code':'COMMAND_CANCELLED','message':'Installation cancelled; inspect '+str(state)},'elapsedSeconds':round(time.monotonic()-started,3)}));return 1
    except (OSError,ValueError,KeyError) as error:
        print(json.dumps({'schemaVersion':1,'status':'failed','error':{'code':'INSTALL_IO','message':type(error).__name__+'; inspect '+str(state)},'elapsedSeconds':round(time.monotonic()-started,3)}));return 1
    finally:
        for sig in handlers: signal.signal(sig,signal.SIG_IGN)
        if token and (commands is None or not commands.termination_failed):
            try:
                if json.loads((lock/'owner.json').read_text())['token']==token: shutil.rmtree(lock)
            except (OSError,ValueError,KeyError): pass
        for sig, handler in handlers.items(): signal.signal(sig,handler)

if __name__=='__main__': sys.exit(main())
