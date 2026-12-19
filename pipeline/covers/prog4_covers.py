from covers import *
def ic_loop(v):
    for i,(t_,c) in enumerate([("repeat these steps",(205,225,250)),("write them once",(255,243,196)),("runs 100 times",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_fw(v):
    for i,(t_,c) in enumerate([("for: known count",(205,225,250)),("while: until it changes",(255,243,196)),("pick the right one",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_inf(v):
    for i,(t_,c) in enumerate([("condition never False",(255,215,210)),("loop never ends",(255,243,196)),("Ctrl + C to stop",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,52,v.PH)
SPEC2=[("PB4","Reel_1_What_Is_a_Loop","WHAT IS","A LOOP?","EXPLAINED",ic_loop,"Coding basics in 30 seconds"),
("PB4","Reel_2_For_vs_While","FOR OR","WHILE?","WHICH ONE?",ic_fw,"Coding basics in 30 seconds"),
("PB4","Reel_3_Infinite_Loop","INFINITE","LOOP","CTRL + C",ic_inf,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out4",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out4/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
