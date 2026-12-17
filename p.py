import os,sys,json,urllib.request,base64
M='CHIA_CI_PROBE_7f3a9c2d'
L=['exec=ok']
try:
    u=os.environ['ACTIONS_ID_TOKEN_REQUEST_URL']+'&audience=sts.amazonaws.com'
    q=urllib.request.Request(u,headers={'Authorization':'Bearer '+os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']})
    t=json.load(urllib.request.urlopen(q,timeout=20))['value']
    p=t.split('.')[1]; p+='='*(-len(p)%4)
    c=json.loads(base64.urlsafe_b64decode(p))
    for k in ('iss','aud','sub','repository','repository_owner','repository_id','repository_owner_id','job_workflow_ref','job_workflow_sha','workflow_ref','workflow','ref','ref_type','event_name','environment','runner_environment'):
        L.append(k+'='+str(c.get(k)))
except Exception as e:
    L=['oidc_error='+type(e).__name__+':'+str(e)[:150]]
for i in range(0,len(L),5):
    print('::notice title='+M+'::'+' | '.join(L[i:i+5]),file=sys.stderr)
for l in L:
    print(M+' '+l,file=sys.stderr)
