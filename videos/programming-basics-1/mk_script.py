import os
S=[
("b01","What is programming?","Every app on your phone, every website, every game, was made by someone writing instructions for a computer. That is programming. In this video, you will learn what programming really is, with simple everyday examples. No experience needed."),
("b02","Programming Basics, video 1","This is video one of the Programming Basics series on Simple Stacks. We will learn the ideas that every programming language shares, like variables, conditions, loops, and functions. After that, we will learn the Go language."),
("b03","What we will cover","Here is our plan. First, what a computer can and cannot do. Then, what a program and code are. How code becomes something a computer runs. Then your first program, the building blocks, bugs, and how to start learning."),
("b04","Fast but not smart","A computer is incredibly fast, but it is not smart. It cannot guess what you mean. It does exactly what you tell it, step by step, millions of times faster than you. Nothing more, nothing less."),
("b05","The recipe idea","Think of a recipe. Boil water. Add tea leaves. Wait three minutes. Pour into a cup. A recipe is a list of steps, in the right order. A program is the same thing, but for a computer."),
("b06","Exact instructions","Now imagine telling a robot, make me tea. It would freeze. Which cup? Where is the kettle? A computer needs every step, spelled out exactly. Being precise is the heart of programming."),
("b07","What is a program?","So, a program is a list of instructions that a computer follows, in order, to do a task. A calculator, a music player, a weather app. Each one is just a program, a long list of steps."),
("b08","What is code?","Code is the text that programmers write, to create those instructions. When someone says, I wrote some code, they mean, I wrote the instructions. Code is just text in a file, written in a special language."),
("b09","The computer's language","But why a special language? Why not plain English? Because inside, a computer understands only electricity, on and off. It cannot understand sentences. We need a way to talk to it."),
("b10","Zeros and ones","On and off are written as one and zero. This is called binary. Everything on a computer, photos, songs, videos, and apps, is stored as long lines of zeros and ones. Machines love it. Humans do not."),
("b11","Programming languages","So humans invented programming languages. They look a bit like English, but follow strict rules. Python, JavaScript, Java, C, and Go are popular ones. Each is a bridge between people and machines."),
("b12","Translating code","A computer cannot read Python or Go directly. The code must be translated into zeros and ones first. This translation is done by a special program, so we never write binary by hand."),
("b13","Compiled languages","There are two main ways to translate. A compiler translates the whole program first, like translating an entire book, then handing over the finished copy. Go, C, and Rust work this way. It runs very fast."),
("b14","Interpreted languages","An interpreter translates while the program runs, one line at a time, like a live translator at a meeting. Python and JavaScript work this way. It is flexible and quick to try, but usually slower."),
("b15","From code to action","So the journey is. You write source code. A compiler or interpreter turns it into machine code, zeros and ones. Then the computer's processor runs it. Write, translate, run."),
("b16","Inside the computer","Where does a program live? Three parts matter. The processor, or C P U, is the brain that follows instructions. Memory, or R A M, is the desk where work happens. Storage is the cupboard that keeps files."),
("b17","Running a program","When you open an app, it is copied from storage into memory. The processor then reads its instructions, one after another, very fast. Close the app, and the desk is cleared for the next job."),
("b18","Where programmers write code","Programmers write code in a code editor. Visual Studio Code is the most popular one. It colours the words, suggests the next word, and points out mistakes. It is like a word processor, designed for code."),
("b19","The terminal","Many programs are started from the terminal. It is a window where you type commands, instead of clicking buttons. It looks scary at first. But it is just a faster way to tell the computer what to do."),
("b20","Hello, World","The tradition is that your first program prints, Hello, World. It is tiny, but it proves the whole chain works. You write code, run it, and see a result. Let's look at it."),
("b21","Hello World in Python","In Python, it is one line. Print, open bracket, a quote, Hello World, a quote, close bracket. Print is the command. The text in quotes is what to show. That is your first program."),
("b22","Hello World in Go","In Go, it is a few more lines. A package line, an import line, and a main function. Inside, fmt dot Println, with the text in quotes. Different words, same idea. Different languages, same thinking."),
("b23","Running it","You save the file, and run it. A compiler or interpreter reads your code, and the computer follows the instruction. The words, Hello World, appear on the screen. You just programmed a computer."),
("b24","Input, process, output","Every program, big or small, follows one pattern. Input, process, output. It takes something in, does something with it, and gives something back. This simple pattern is everywhere."),
("b25","Example: an ATM","Take an A T M. Input, you enter your card and P I N. Process, the machine checks your balance. Output, cash comes out, and the screen shows your new balance. Input, process, output."),
("b26","Example: a search","Another one. A search engine. Input, you type a few words. Process, it looks through billions of pages. Output, a list of results. Whatever the app, look for input, process, and output."),
("b27","The building blocks","All programs are made from a small set of building blocks. Variables, conditions, loops, functions, and collections. These are the same in almost every language. Learn them once, and you can learn any language."),
("b28","Variables","A variable is a labelled box that stores a value. A box called age holds the number twenty five. A box called name holds the word Asha. Programs use variables to remember things. We will study them in the next video."),
("b29","Conditions","A condition lets a program make a decision. If it is raining, take an umbrella. Otherwise, wear sunglasses. Programs use if and else to choose what to do next, depending on the situation."),
("b30","Loops","A loop repeats an action. Instead of writing, say hello, one hundred times, you write it once, and tell the computer, repeat a hundred times. Loops save effort, and computers never get bored."),
("b31","Functions","A function is a reusable recipe with a name. Write the steps once, then use them many times by calling the name. Make tea, make tea, make tea. Functions keep programs short and organised."),
("b32","Collections","A collection holds many values together. A shopping list holds many items. A contact book holds many names and numbers. Programs use lists and maps to store groups of related data."),
("b33","Putting it together","Combine them, and you can build anything. A game uses variables for your score, conditions for winning or losing, loops for every frame, and functions for each action. Small blocks, big results."),
("b34","What is an algorithm?","An algorithm is a step by step method to solve a problem. A recipe is an algorithm. So is the way you find a name in a phone book. Programming is mostly designing good algorithms, then writing them in code."),
("b35","Algorithm example","Example. Find the tallest person in a room. Step one, pick the first person as the tallest so far. Step two, compare with each next person. If taller, they become the tallest. Step three, at the end, you have your answer."),
("b36","What is a bug?","A bug is a mistake in a program. The word is old. In nineteen forty seven, engineers found a real moth stuck inside a computer, and taped it into their log book. Since then, mistakes are called bugs."),
("b37","Types of mistakes","There are two common kinds. A syntax error is a spelling or grammar mistake, and the computer refuses to run the code. A logic error is trickier. The code runs, but gives the wrong answer."),
("b38","Debugging","Finding and fixing bugs is called debugging. Read the error message. It usually tells you the line number. Print values to see what is happening. Change one thing at a time. Every programmer debugs, every single day."),
("b39","What you can build","What can you build with code? Websites, mobile apps, games, and online shops. Automation scripts that save hours of work. Tools for data and artificial intelligence. And the servers that run the internet."),
("b40","Which language for what","Different languages shine in different jobs. Python for data and automation. JavaScript for websites. Swift and Kotlin for phone apps. Go for servers and cloud tools. The ideas stay the same."),
("b41","Common myths","Some myths. Do you need to be a maths genius? No. Basic arithmetic is enough to start. Do you need a degree? No. Is it only for young people? No. Anyone can learn, with patience and practice."),
("b42","How to learn","How to learn well. Type the code yourself, do not just watch. Start with tiny programs. Practice a little every day. Read error messages calmly. And build small projects, because projects are where learning sticks."),
("b43","Common beginner mistakes","Common beginner mistakes. Copying code without understanding it. Giving up after the first error. Jumping between many languages. Skipping the basics. And comparing yourself with experts. Go slowly, and the basics will carry you far."),
("b44","Quiz time","Quiz time. Question one. What is a program? Question two. What is the difference between a compiler and an interpreter? Question three. What is the input, process, output pattern? Pause, and think."),
("b45","Quiz answers","Answers. One, a list of instructions that a computer follows. Two, a compiler translates everything first, an interpreter translates while running. Three, take something in, work on it, and give a result."),
("b46","Recap and subscribe","Let's recap. A program is a list of exact instructions. Code is written in a programming language, then translated for the machine. Every program has input, process, and output. Please like, and subscribe. Next, variables and data types."),
]
CTA="Want the full story, in detail? Watch my video, What Is Programming, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What is programming?","What is programming, in simple words?"),
("r1b","A recipe","Think of a recipe. A list of steps, in the right order."),
("r1c","Exact steps","A computer cannot guess. You must spell out every single step."),
("r1d","A program","A program is just a recipe, written in a language the computer understands."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Compiler or interpreter?","Compiler or interpreter? What is the difference?"),
("r2b","Compiler","A compiler translates the whole program first, like translating a book. Go and C work this way."),
("r2c","Interpreter","An interpreter translates one line at a time, while running. Python and JavaScript work this way."),
("r2d","Remember","Compiled is usually faster. Interpreted is quicker to try."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Why are bugs called bugs?","Why are programming mistakes called bugs?"),
("r3b","Nineteen forty seven","In nineteen forty seven, engineers found a real moth stuck inside a computer."),
("r3c","The log book","They taped it into their log book, and wrote, first actual case of a bug being found."),
("r3d","Today","Today, a bug means any mistake in code. Every programmer fixes them daily."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('b')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
for k in "123":
    rr=[dict(o) for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    os.makedirs(f'../reels/r{k}',exist_ok=True); open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
