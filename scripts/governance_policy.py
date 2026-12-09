"""治理策略共享层：scope、tier 与 gh 调用重试。供 scorecard/enforcement 共用。"""
import json,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
ACCOUNTS=['holtwood','holtwood-systems','holtwood-projects','holtwood-genomics']
def gh(args):
 return subprocess.run(['gh',*args],capture_output=True,text=True)
def gh_retry(args,tries=2):
 for i in range(tries):
  r=gh(args)
  if r.returncode==0:return r
  if i+1<tries:time.sleep(1)
 return r
def load_policy(path=None):
 return json.load(open(path or ROOT/'data/branch-protection-policy.json'))
def scoped_repos():
 rows=[];errors=[]
 for acct in ACCOUNTS:
  r=gh_retry(['repo','list',acct,'--limit','200','--json','nameWithOwner,isFork,isArchived,visibility,defaultBranchRef'])
  if r.returncode:errors.append(acct);continue
  for x in json.loads(r.stdout):
   full=x['nameWithOwner']
   if x['visibility']=='PUBLIC' and not x['isFork'] and not x['isArchived'] and not full.endswith('/.github'):
    rows.append({'repo':full,'branch':(x.get('defaultBranchRef') or {}).get('name') or 'main'})
 return rows,errors
def tier(full,policy):
 if full in policy.get('strict',{}):return 'strict'
 if full in set(policy.get('exempt_display_or_legacy',[])):return 'exempt'
 return 'basic'
