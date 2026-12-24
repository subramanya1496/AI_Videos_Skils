from covers import *
def ic_li(v):
    for i,(t_,c) in enumerate([("1. understand the problem",(205,225,250)),("2. plan in small steps",(255,243,196)),("3. code one piece, 4. test",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_ld(v):
    for i,(t_,c) in enumerate([("fake code in plain English",(205,225,250)),("plan before you code",(255,243,196)),("computers cannot run it",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_ix(v):
    for i,(t_,c) in enumerate([("shrink the problem",(255,215,210)),("explain it to a duck",(255,243,196)),("take a walk, then retry",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,52,v.PH)
SPEC2=[("PB8","Reel_1_Four_Steps","SOLVE ANY","PROBLEM","4 STEPS",ic_li,"Coding basics in 30 seconds"),
("PB8","Reel_2_What_Is_Pseudo_Code","PSEUDO","CODE?","EXPLAINED",ic_ld,"Coding basics in 30 seconds"),
("PB8","Reel_3_When_You_Are_Stuck","STUCK?","TRY THIS","CODING TIP",ic_ix,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out8",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out8/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
