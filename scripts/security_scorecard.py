#!/usr/bin/env python3
"""公开仓安全治理 scorecard：策略感知的审计报告；豁免不计入行动缺口。"""
import json
from pathlib import Path
from governance_policy import scoped_repos,tier,load_policy,gh_retry,ROOT
OUTJ=ROOT/'data/security-scorecard.json';OUTM=ROOT/'catalog/security-scorecard.md';policy=load_policy()
def api_json(path):
 r=gh_retry(['api',path])
 if r.returncode:return None
 try:return json.loads(r.stdout)
 except json.JSONDecodeError:return None
rows=[];errors=[]
for item in scoped_repos()[0]:
 full,branch=item['repo'],item['branch'];meta=api_json(f'repos/{full}')
 if meta is None:errors.append(full);continue
 sec=meta.get('security_and_analysis') or {};enabled=lambda n:(sec.get(n) or {}).get('status')=='enabled'
 # 分支保护接口瞬时 404/5xx 不应写成“未保护”；重试后仍失败记 error，不造假阴性。
 pr=gh_retry(['api',f'repos/{full}/branches/{branch}/protection'],3)
 protected=pr.returncode==0
 prot=json.loads(pr.stdout) if protected else {}
 actual_contexts=((prot.get('required_status_checks') or {}).get('contexts') or [])
 want=policy['strict'].get(full,[])
 t=tier(full,policy)
 compliant=protected and (t!='strict' or (all(c in actual_contexts for c in want) and (prot.get('enforce_admins') or {}).get('enabled') is True))
 rows.append({'repo':full,'tier':t,'license':(meta.get('license') or {}).get('spdx_id') or 'missing','ci':(api_json(f'repos/{full}/actions/workflows') or {}).get('total_count',0)>0,'dependabot_alerts':enabled('dependabot_security_updates'),'secret_scanning':enabled('secret_scanning'),'push_protection':enabled('secret_scanning_push_protection'),'branch_protection':protected,'branch_compliant':compliant,'required_contexts':actual_contexts})
action=[r for r in rows if r['tier']!='exempt'];exempt=[r for r in rows if r['tier']=='exempt']
missing={k:[r['repo'] for r in action if not r[k]] for k in ['ci','dependabot_alerts','secret_scanning','push_protection','branch_compliant']}
missing_license=[r['repo'] for r in action if r['license'] in ('missing','NOASSERTION')]
data={'generated_by':'scripts/security_scorecard.py','scope':'public, non-archived, non-fork, excluding .github','repo_count':len(rows),'actionable_count':len(action),'missing_license':missing_license,'missing':missing,'exempt_unprotected':[r['repo'] for r in exempt if not r['branch_protection']],'errors':errors,'repos':rows}
OUTJ.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
lines=['# 公开仓安全治理 Scorecard\n','范围：公开、未归档、非 fork 仓；豁免仓不计入行动缺口。\n',f'- 仓库数：{len(rows)}（行动范围 {len(action)}，豁免 {len(exempt)}）',f'- 缺 LICENSE：{len(missing_license)}',f'- 缺 CI：{len(missing["ci"])}',f'- 缺 Dependabot security updates：{len(missing["dependabot_alerts"])}',f'- 缺 secret scanning：{len(missing["secret_scanning"])}',f'- 缺 push protection：{len(missing["push_protection"])}',f'- 分支保护不合规：{len(missing["branch_compliant"])}',f'- 豁免且未保护（风险接受）：{len(data["exempt_unprotected"])}\n','## 行动缺口\n']
for k,vs in [('license',missing_license),*missing.items()]:
 lines += [f'### {k}\n']+([f'- `{v}`' for v in vs] or ['- 无'])+['']
lines += ['## 豁免且未保护\n']+([f'- `{v}`' for v in data['exempt_unprotected']] or ['- 无'])
OUTM.write_text('\n'.join(lines)+'\n')
print(f'scorecard repos={len(rows)} actionable={len(action)} errors={len(errors)}')
if errors:print('errors:',errors)
