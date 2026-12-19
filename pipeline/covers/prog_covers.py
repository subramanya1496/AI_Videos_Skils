from covers import *
def ic_recipe(v):
    for i,(t_,c) in enumerate([("1  boil water",(205,225,250)),("2  add tea",(205,238,215)),("3  pour a cup",(255,243,196))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_ci(v):
    for i,(t_,c) in enumerate([("Compiler: translate first",(205,225,250)),("Interpreter: line by line",(255,243,196)),("Both run your code",(205,238,215))]): pill(v,120,1100+i*150,960,1220+i*150,t_,c,50,v.PH)
def ic_bug(v):
    for i,(t_,c) in enumerate([("1947: a real moth",(255,243,196)),("Found in a computer",(205,225,250)),("Bug = a mistake",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,54,v.PH)
SPEC2=[("Programming Basics","Reel_1_What_Is_Programming","WHAT IS A","PROGRAM?","EXPLAINED",ic_recipe,"Coding basics in 30 seconds"),
("Programming Basics","Reel_2_Compiler_vs_Interpreter","COMPILER VS","INTERPRETER","EXPLAINED",ic_ci,"Coding basics in 30 seconds"),
("Programming Basics","Reel_3_Why_Bugs_Are_Called_Bugs","WHY CALLED","BUGS?","1947 STORY",ic_bug,"Coding basics in 30 seconds")]
if __name__=="__main__":
    import os; os.makedirs("out",exist_ok=True)
    for t_,name,a,b,c,ic,tag in SPEC2: build(f"out/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag); print(name)
