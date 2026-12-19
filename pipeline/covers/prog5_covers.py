from covers import *
def ic_fn(v):
    for i,(t_,c) in enumerate([("a named block of code",(205,225,250)),("write it once",(255,243,196)),("use it anywhere",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_pr(v):
    for i,(t_,c) in enumerate([("print: show on screen",(205,225,250)),("return: give a value back",(255,243,196)),("need it later? return",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_pa(v):
    for i,(t_,c) in enumerate([("parameter: the blank",(255,215,210)),("argument: the value",(255,243,196)),("same idea, two names",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,52,v.PH)
SPEC2=[("PB5","Reel_1_What_Is_a_Function","WHAT IS A","FUNCTION?","EXPLAINED",ic_fn,"Coding basics in 30 seconds"),
("PB5","Reel_2_Print_vs_Return","PRINT OR","RETURN?","THE TRAP",ic_pr,"Coding basics in 30 seconds"),
("PB5","Reel_3_Parameter_vs_Argument","PARAMETER","ARGUMENT?","SAME IDEA",ic_pa,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out5",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out5/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
