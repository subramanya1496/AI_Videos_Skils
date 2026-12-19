from covers import *
def ic_li(v):
    for i,(t_,c) in enumerate([("one variable, many items",(205,225,250)),("kept in order",(255,243,196)),("counted from zero",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_ld(v):
    for i,(t_,c) in enumerate([("list: by position",(205,225,250)),("dictionary: by label",(255,243,196)),("pick the right one",(205,238,215))]): pill(v,100,1100+i*150,980,1220+i*150,t_,c,50,v.PH)
def ic_ix(v):
    for i,(t_,c) in enumerate([("first item: index 0",(255,215,210)),("3 items: last is 2",(255,243,196)),("index 3 crashes",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,52,v.PH)
SPEC2=[("PB6","Reel_1_What_Is_a_List","WHAT IS","A LIST?","EXPLAINED",ic_li,"Coding basics in 30 seconds"),
("PB6","Reel_2_List_vs_Dictionary","LIST OR","DICTIONARY?","WHICH ONE?",ic_ld,"Coding basics in 30 seconds"),
("PB6","Reel_3_Why_Zero","WHY START","AT ZERO?","INDEXES",ic_ix,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out6",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out6/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
