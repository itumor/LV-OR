"""One ten-minute block per skill per day. Dates are in Riga."""
import argparse, csv
from pathlib import Path
from ortools.sat.python import cp_model as cp

skills=dict(W='Writing',R='Reading',L='Listening',S='Speaking')
initial=dict(W=5,R=4,L=2,S=2)
def needs(scores,k):
    if not scores: return initial[k], 'unknown • historical priority only'
    if scores[-1]<3: return 4,'below practice floor'
    if scores[-1]==3: return 3,'borderline'
    if len(scores)<2 or scores[-2]<4: return 1,'promising • confirm on a new task'
    return 0,'two strong practice results • pause'

def solve(rows=(),start=13,minutes=30):
    days=range(start,18)
    past={k:[] for k in skills}
    done=set()
    for d,k,s in sorted(rows):
        if not (13<=d<=start and k in skills and 0<=s<=5) or (d,k) in done:
            raise ValueError('Check dates, scores and duplicate skill/day. Set --day to latest date or later.')
        done.add((d,k))
        past[k].append(s)
    target={k:needs(past[k],k)[0] for k in skills}
    m=cp.CpModel()
    x={(d,k):m.new_bool_var(f'{d}{k}') for d in days for k in skills}
    for d in days:
        m.add(sum(x[d,k] for k in skills)<=max(0,minutes//10-sum((d,k) in done for k in skills)))
        for k in skills:
            if (d,k) in done: m.add(x[d,k]==0)
    cost=[]
    for i,k in enumerate(skills):
        n=sum(x[d,k] for d in days)
        m.add(n<=target[k])
        # Each successive block has lower priority. First screens dominate repeats.
        for j in range(target[k]):
            taken=m.new_bool_var(f'{k}{j}')
            m.add(n>=j+1).only_enforce_if(taken)
            m.add(n<=j).only_enforce_if(~taken)
            weight=[100,40,25,15,8][j]+target[k]
            cost.append(-10000*weight*taken)
        for d in days:
            cost.append((100+(d-start)*(target[k]*5+4-i))*x[d,k])
            if d>start:
                pair=m.new_bool_var(f'p{d}{k}')
                m.add(pair>=x[d,k]+x[d-1,k]-1)
                cost.append(40*pair)
        if not past[k]:
            for d in days:
                missing=m.new_bool_var(f"waiting{d}{k}")
                m.add(sum(x[t,k] for t in range(start,d+1))+missing>=1)
                cost.append((100+target[k]*5-i)*missing)
    m.minimize(sum(cost))
    solver=cp.CpSolver()
    solver.parameters.num_search_workers=1
    if solver.solve(m)!=cp.OPTIMAL: raise RuntimeError('No verified optimum')
    plan={d:sorted([k for k in skills if solver.value(x[d,k])],
                   key=lambda k:(bool(past[k]) or any(solver.value(x[t,k]) for t in range(start,d)), -target[k])) for d in days}
    return plan,target,past

def task_labels(plan,past):
    available = dict(W=5,R=5,L=3,S=3)
    used = {k: len(v) for k,v in past.items()}
    labels = {}
    for d, ks in plan.items():
        labels[d] = []
        for k in ks:
            used[k] += 1
            code = f"{k}{used[k]}" if used[k] <= available[k] else "fresh"
            labels[d].append(f"{skills[k]} ({code})")
    return labels

def main():
    a=argparse.ArgumentParser()
    a.add_argument('--day',type=int,choices=range(13,18),default=13)
    a.add_argument('--minutes',type=int,default=30)
    a.add_argument('--log',type=Path,default=Path(__file__).with_name('results.csv'))
    a.add_argument('--record',nargs=2,metavar=('SKILL','SCORE'))
    args=a.parse_args()
    if args.minutes<0: a.error('Minutes must be nonnegative')
    rows=[]
    if args.log.exists():
        with args.log.open() as f:
            rows=[(int(d),k,int(s)) for d,k,s in csv.reader(f) if d!='day']
    if args.record: rows.append((args.day,args.record[0].upper(),int(args.record[1])))
    try:
        plan,target,past=solve(rows,args.day,args.minutes)
    except ValueError as exc:
        a.error(str(exc))
    if args.record:
        with args.log.open('a') as f: csv.writer(f).writerow(rows[-1])
    print('RIGA  •  13–17 DEC 2026    |    CP-SAT OPTIMAL    |    practice only')
    for k in skills:
        print(k,skills[k],past[k] or '—',needs(past[k],k)[1], '→',target[k],'requested blocks')
    for d,labels in task_labels(plan,past).items():
        print(d,'Dec  ',10*len(labels),'min  ',' → '.join(labels) or 'Rest')
    n=sum(map(len,plan.values()))
    print('Remaining:',10*n,'min. Equal blocks to cover largest quota:',40*max(target.values()),'min.')
    for k in skills:
        gap=target[k]-sum(k in ks for ks in plan.values())
        if gap: print('UNMET',skills[k],gap,'blocks. Time or distinct days insufficient.')
    for ks in plan.values():
        if ks:
            k=ks[0]
            print('Next:',skills[k], '• 10 min •',needs(past[k],k)[1], '• use fresh material in START.html')
            break
if __name__=='__main__': main()
