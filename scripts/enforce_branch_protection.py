#!/usr/bin/env python3
"""按 data/branch-protection-policy.json 批量执行公开仓分支保护。幂等、可复执。"""
import json,subprocess
p=json.load(open('data/branch-protection-policy.json'))
strict=p['strict']; exempt=set(p['exempt_display_or_legacy'])
score=json.load(open('data/security-scorecard.json'))
targets=[r for r in score['missing']['branch_protection'] if r not in exempt] + [r for r in strict if r not in exempt]
seen=[]
for r in targets:
 if r not in seen: seen.append(r)
def run(args,input=None):
 return subprocess.run(args,input=input,text=True,capture_output=True)
results=[]
for full in seen:
 meta=run(['gh','api',f'repos/{full}','--jq','.default_branch'])
 if meta.returncode: results.append((full,'error-read-branch')); continue
 branch=meta.stdout.strip()
 contexts=strict.get(full)
 body={
  'required_status_checks':({'strict':False,'contexts':contexts} if contexts else None),
  'enforce_admins': bool(contexts),
  'required_pull_request_reviews': None,
  'restrictions': None,
  'required_linear_history': False,
  'allow_force_pushes': False,
  'allow_deletions': False,
  'block_creations': False,
  'required_conversation_resolution': False,
  'lock_branch': False,
  'allow_fork_syncing': False,
 }
 out=run(['gh','api','-X','PUT',f'repos/{full}/branches/{branch}/protection','--input','-'],json.dumps(body))
 results.append((full,'strict' if contexts else 'basic' if out.returncode==0 else 'error:'+out.stderr.strip().split('\n')[0][:100]))
for x in results: print(*x,sep='\t')
print('applied',sum(1 for _,s in results if s in ('strict','basic')),'errors',sum(1 for _,s in results if s.startswith('error')),'exempt',len(exempt))
raise SystemExit(1 if any(s.startswith('error') for _,s in results) else 0)
