from covers import *
def ic_box(v):
    for i,(t_,c) in enumerate([("age = 25",(205,225,250)),("The label is the name",(255,243,196)),("The box holds a value",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,54,v.PH)
def ic_types(v):
    for i,(t_,c) in enumerate([("int  and  float",(205,225,250)),("string  (text)",(255,243,196)),("boolean  (True / False)",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,54,v.PH)
def ic_55(v):
    for i,(t_,c) in enumerate([("5 + 5 = 10",(205,225,250)),("\"5\" + \"5\" = \"55\"",(255,243,196)),("Types matter",(205,238,215))]): pill(v,140,1100+i*150,940,1220+i*150,t_,c,56,v.PH)
SPEC2=[("PB2","Reel_1_What_Is_a_Variable","WHAT IS A","VARIABLE?","EXPLAINED",ic_box,"Coding basics in 30 seconds"),
("PB2","Reel_2_Four_Data_Types","4 BASIC","DATA TYPES","IN 30 SEC",ic_types,"Coding basics in 30 seconds"),
("PB2","Reel_3_Why_5_Plus_5_Is_55","WHY 5+5","= 55?","TEXT TRICK",ic_55,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out2",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out2/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag)
