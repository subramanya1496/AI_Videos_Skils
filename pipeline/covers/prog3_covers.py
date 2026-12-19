from covers import *
def ic_if(v):
    for i,(t_,c) in enumerate([("if raining:",(205,225,250)),("take an umbrella",(255,243,196)),("else: sunglasses",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_eq(v):
    for i,(t_,c) in enumerate([("age = 18   assigns",(205,225,250)),("age == 18   compares",(255,243,196)),("one assigns, two compare",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_log(v):
    for i,(t_,c) in enumerate([("and: both true",(205,225,250)),("or: one is enough",(255,243,196)),("not: flips it",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
SPEC2=[("PB3","Reel_1_What_Is_an_If_Statement","WHAT IS","IF  ELSE?","EXPLAINED",ic_if,"Coding basics in 30 seconds"),
("PB3","Reel_2_Single_vs_Double_Equals","= OR ==","WHICH ONE?","THE TRAP",ic_eq,"Coding basics in 30 seconds"),
("PB3","Reel_3_And_Or_Not","AND","OR  NOT","IN 30 SEC",ic_log,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out3",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out3/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
