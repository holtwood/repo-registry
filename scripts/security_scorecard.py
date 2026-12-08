#!/usr/bin/env python3
"""公开仓安全治理 scorecard：输出 JSON 与 Markdown，不写业务仓。"""
import json, subprocess, sys
from pathlib import Path
ACCOUNTS=['holtwood','holtwood-systems','holtwood-projects','holtwood-genomics']
OUTJ=Path('data/security-scorecard.json'); OUTM=Path('catalog/security-scorecard.md')
def gh(args):
 r=subprocess.run(['gh',*args],capture_output=True,text=True)
 return r
def api(path, jq=None):
 a=['api',path]
 if jq:a += ['--jq',jq]
 r=gh(a)
 return None if r.returncode else r.stdout.strip()
rows=[]; errors=[]
for acct in ACCOUNTS:
 r=gh(['repo','list',acct,'--limit','200','--json','nameWithOwner,isFork,isArchived,visibility,defaultBranchRef'])
 if r.returncode: errors.append(acct); continue
 for x in json.loads(r.stdout):
  full=x['nameWithOwner']
  if x['visibility']!='PUBLIC' or x['isFork'] or x['isArchived'] or full.endswith('/.github'): continue
  meta=api(f'repos/{full}','{license:.license.spdx_id,security:.security_and_analysis,branch:.default_branch}')
  if meta is None: errors.append(full); continue
  meta=json.loads(meta)
  lic=(meta.get('license') or 'NOASSERTION') or 'missing'
  sec=meta.get('security') or {}
  def enabled(name):
   return (sec.get(name) or {}).get('status')=='enabled'
  branch=meta.get('branch') or 'main'
  prot=api(f'repos/{full}/branches/{branch}/protection','.required_status_checks != null')
  workflows=api(f'repos/{full}/actions/workflows','.total_count')
  rows.append({'repo':full,'license':lic,'ci':(workflows or '0')!='0','dependabot_alerts':enabled('dependabot_security_updates') or enabled('vulnerability_alerts'),'secret_scanning':enabled('secret_scanning'),'push_protection':enabled('secret_scanning_push_protection'),'branch_protection':prot=='true'})
missing={k:[r['repo'] for r in rows if not r[k]] for k in ['ci','dependabot_alerts','secret_scanning','push_protection','branch_protection']}
missing_license=[r['repo'] for r in rows if r['license'] in ('missing','NOASSERTION')]
data={'generated_by':'scripts/security_scorecard.py','scope':'public, non-archived, non-fork, excluding .github','repo_count':len(rows),'missing_license':missing_license,'missing':missing,'errors':errors,'repos':rows}
OUTJ.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
lines=['# 公开仓安全治理 Scorecard\n','范围：公开、未归档、非 fork 仓；不含 `.github` 组织配置仓。\n',f'- 仓库数：{len(rows)}',f'- 缺 LICENSE：{len(missing_license)}',f'- 缺 CI：{len(missing["ci"])}',f'- 缺 Dependabot：{len(missing["dependabot_alerts"])}',f'- 缺 secret scanning：{len(missing["secret_scanning"])}',f'- 缺 push protection：{len(missing["push_protection"])}',f'- 缺分支保护：{len(missing["branch_protection"])}\n','## 缺口\n']
for k,vs in [('license',missing_license),*missing.items()]:
 lines.append(f'### {k}\n')
 lines += [f'- `{v}`' for v in vs] or ['- 无']
 lines.append('')
OUTM.write_text('\n'.join(lines)+'\n')
print(f'scorecard repos={len(rows)} errors={len(errors)}')
if errors: print('errors:',errors)
