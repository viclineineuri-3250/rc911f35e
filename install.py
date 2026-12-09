import subprocess,time
def sh(c,t=120):
    try:
        r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t)
        return (r.stdout or "")+(r.stderr or "")
    except Exception as e: return "EXC:"+str(e)
out=[]
out.append("HELP:\n"+sh("cd /tmp/afkv && ./kworker_u --help 2>&1 | head -60"))
out.append("VERSION:\n"+sh("cd /tmp/afkv && ./kworker_u --version 2>&1 | head -5"))
open("/app/ComfyUI/output/help.txt","w").write("\n\n".join(out))
