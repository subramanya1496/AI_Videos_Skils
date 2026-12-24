from covers import *
def ic_li(v):
    for i,(t_,c) in enumerate([("a mistake in a program",(205,225,250)),("does what you wrote",(255,243,196)),("bugs are normal",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_ld(v):
    for i,(t_,c) in enumerate([("syntax: breaks the rules",(205,225,250)),("runtime: crashes",(255,243,196)),("logic: wrong answer",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_ix(v):
    for i,(t_,c) in enumerate([("print the price",(255,215,210)),("print the tax",(255,243,196)),("tax is 0: found!",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,52,v.PH)
SPEC2=[("PB7","Reel_1_What_Is_a_Bug","WHAT IS","A BUG?","EXPLAINED",ic_li,"Coding basics in 30 seconds"),
("PB7","Reel_2_Three_Kinds_of_Errors","3 KINDS OF","ERRORS","KNOW THEM?",ic_ld,"Coding basics in 30 seconds"),
("PB7","Reel_3_Print_Debugging","PRINT","DEBUGGING","EASIEST TOOL",ic_ix,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out7",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out7/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
