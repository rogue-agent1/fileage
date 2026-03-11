#!/usr/bin/env python3
"""fileage - Show file ages and find old/new files. Zero deps."""
import sys,os,time,datetime
def age_str(secs):
    if secs<60:return f'{secs:.0f}s'
    if secs<3600:return f'{secs/60:.0f}m'
    if secs<86400:return f'{secs/3600:.1f}h'
    return f'{secs/86400:.1f}d'
def main():
    paths=sys.argv[1:] or ['.']
    now=time.time();files=[]
    for p in paths:
        if os.path.isdir(p):
            for root,_,fns in os.walk(p):
                for f in fns:fp=os.path.join(root,f);files.append((fp,os.path.getmtime(fp)))
        else:files.append((p,os.path.getmtime(p)))
    files.sort(key=lambda x:x[1],reverse=True)
    for fp,mt in files[:30]:
        age=now-mt;dt=datetime.datetime.fromtimestamp(mt)
        print(f'{age_str(age):>8s}  {dt.strftime("%Y-%m-%d %H:%M")}  {fp}')
    print(f'\n{len(files)} files total')
if __name__=='__main__':main()
