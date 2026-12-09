#!/usr/bin/env python3
"""把 branch-protection-policy.json 收敛到远端；覆盖所有在 scope 内的非豁免仓，而不是只补一次性缺口。"""
import json
from governance_policy import load_policy,scoped_repos,tier,gh_retry
p=load_policy(); rows,read_errors=scoped_repos(); results=[]
def run(args,input=None):
 return subprocess.run(args,input=input,text=True,capture_output=True)
import subprocess
for row in rows:
 full,branch=row['repo'],row['branch']; t=tier(full,p)
 if t=='exempt':results.append((full,'exempt-skip'));continue
 contexts=p['strict'].get(full)
 body={'required_status_checks':({'strict':False,'contexts':contexts} if contexts else None),'enforce_admins':bool(contexts),'required_pull_request_reviews':None,'restrictions':None,'required_linear_history':False,'allow_force_pushes':False,'allow_deletions':False,'block_creations':False,'required_conversation_resolution':False,'lock_branch':False,'allow_fork_syncing':False}
 out=run(['gh','api','-X','PUT',f'repos/{full}/branches/{branch}/protection','--input','-'],json.dumps(body))
 results.append((full,t if out.returncode==0 else 'error:'+out.stderr.strip().split('\n')[0][:120]))
for x in results:print(*x,sep='\t')
print('scope',len(rows),'errors',sum(1 for _,s in results if s.startswith('error'))+len(read_errors),'exempt',sum(1 for _,s in results if s=='exempt-skip'))
raise SystemExit(1 if read_errors or any(s.startswith('error') for _,s in results) else 0)
