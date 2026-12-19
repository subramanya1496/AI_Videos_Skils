import os
S=[
("b01","Why variables?","Imagine a game that forgot your score every second. Useless, right? Programs need a memory too. They remember your name, your score, and your shopping cart. They do it with variables. In this video, you will learn variables and data types, with simple everyday examples."),
("b02","Programming Basics, video 2","This is video two of the Programming Basics series on Simple Stacks. Last time, we learned what programming is. Today, variables and data types. Next come conditions, loops, functions, collections, and bugs. After that, we use all of it in the Go language."),
("b03","What we will cover","Here is our plan. First, what a variable is. Then how to create one, change it, and name it well. Then data types, numbers, text, and true or false. Then converting types, common mistakes, and a quiz."),
("b04","Why remember?","Why do programs need to remember things? A shopping app remembers your cart. A game remembers your score. A chat app remembers your name. Without memory, every action would start again from zero."),
("b05","A labelled box","The idea is simple. A variable is a labelled box. The label is the name. Inside the box sits a value. A box labelled age, holding twenty five. A box labelled city, holding Pune."),
("b06","Name and value","So every variable has two parts. A name, which is how you find it. And a value, which is what it holds. Use the name, and the computer hands you the value. Simple as that."),
("b07","Creating a variable","Creating a variable is called assigning. In Python, you write the name, an equals sign, and the value. Age equals twenty five. Now the computer has made a box called age, and put twenty five inside."),
("b08","The equals sign","Careful. The equals sign here does not mean equal, like in maths. It means, put this value into that box. Read it as, age gets twenty five. The box is on the left, the value is on the right."),
("b09","Using a variable","Once a variable exists, you can use it. Print age shows twenty five. Age plus one gives twenty six. You never repeat the number. You just use the name, and the value comes along."),
("b10","Changing a value","The word variable means it can vary. You can change what is inside. Score equals zero. Later, score equals ten. The old value is thrown out, and the new one takes its place. The box stays the same."),
("b11","Updating itself","A very common trick. Score equals score plus one. Read it from the right. Take the current score, add one, and put the answer back in the same box. Every game uses this to count points."),
("b12","Many variables","Programs use many variables together. Price is fifty. Quantity is three. Total equals price times quantity. Total is now one hundred fifty. Change the price once, and the total follows."),
("b13","Where they live","Where do these boxes live? In memory, the R A M, our desk from last time. The computer reserves a small space, labels it with your name, and puts your value there. When the program ends, the boxes vanish."),
("b14","Naming rules","Names follow rules. Use letters, digits, and underscores. No spaces. Do not start with a digit. And you cannot use special words that the language already owns, like if or for."),
("b15","Good names","Good names matter. X is short, but what is it? User age tells the story. Choose names that explain themselves. Code is read far more often than it is written, so be kind to your future self."),
("b16","Case and style","Names are case sensitive. Age and age, with a capital, are two different boxes. For names with many words, Python programmers write user underscore age, called snake case. Go programmers write user Age, called camel case. Follow the style of your language."),
("b17","Constants","Some values never change, like pi, or a tax rate. These are called constants. Many languages let you mark them, and by habit, Python writes them in capital letters. It tells readers, do not touch this one."),
("b18","Data types","Now, data types. Not all values are the same kind. Twenty five is a number. Asha is text. Raining or not is a yes or no. The computer needs to know the kind, because each kind behaves differently."),
("b19","Why types matter","Why does it matter? You can add two numbers. You can join two pieces of text. But what is Asha times seven? Types tell the computer which actions make sense, and which do not."),
("b20","Integers","First type, the integer. A whole number, with no decimal point. Age is twenty five. Quantity is three. Minus ten is also an integer. Use integers for counting things."),
("b21","Floats","Second, the float, short for floating point number. A number with a decimal point. Price is nineteen point ninety nine. Temperature is thirty six point six. Use floats for measuring things."),
("b22","Strings","Third, the string. A piece of text, written inside quotes. Asha. Hello world. Even a phone number is usually a string. The name comes from a string of characters, joined like beads on a thread."),
("b23","Booleans","Fourth, the boolean. It has only two possible values, true or false. Is the user logged in? True. Is the cart empty? False. Booleans drive decisions, and we will use them heavily in the conditions video."),
("b24","The four types","So, four basic types. Integer, whole numbers. Float, decimal numbers. String, text. Boolean, true or false. Almost everything a program stores is built from these four."),
("b25","Five or five?","Here is a classic puzzle. Is the number five the same as the text five, in quotes? No! The number five can do maths. The text five is just a character, like a letter. They look alike, but behave differently."),
("b26","Adding vs joining","Watch. Five plus five gives ten. But the text five plus the text five gives five five. Joining text is called concatenation. Same plus sign, different behaviour, because the types are different."),
("b27","Quotes","Quotes are how you tell text from other things. Asha in quotes is text. Asha without quotes is the name of a variable. Forgetting quotes is one of the most common beginner errors."),
("b28","String tools","Strings come with handy tools. You can ask for the length of a string. Hello has five characters. You can change it to upper case. You can join a first name, a space, and a last name."),
("b29","Index from zero","You can also pick out one character. Each position has a number, called an index. And here is a surprise. Counting starts at zero, not one. In Hello, the letter H is at position zero."),
("b30","Decimal warning","A quick warning about decimals. Computers store them in binary, so they can be slightly approximate. Zero point one plus zero point two gives zero point three, with a tiny extra at the end. For money, programmers are careful."),
("b31","Nothing","Sometimes a variable has no value yet. Languages have a special value for nothing. Python calls it None. Go calls it nil. Others call it null. It is not zero, and not empty text. It means, nothing here yet."),
("b32","Type conversion","What if you have text, but need a number? You convert it. The text twenty five becomes the number twenty five with int. A number becomes text with str. This is called type conversion, or casting."),
("b33","Conversion example","Example. A user types their age. Whatever they type arrives as text. To add one to it, convert it to a number first. Otherwise, the program complains. Input arrives as text, so convert it as needed."),
("b34","Checking a type","To check a type, ask the language. In Python, type of twenty five says int. Type of Asha says str. When a result looks strange, checking the type is often the fastest fix."),
("b35","Dynamic vs static","Languages handle types in two ways. Python is dynamic. The box accepts anything, and the type belongs to the value. Go is static. You declare the type, and the box only accepts that type. It is stricter, but catches mistakes early."),
("b36","Python and Go","Here is the same variable in both. Python, age equals twenty five. Go, var age int equals twenty five. Or the short form, age colon equals twenty five, and Go works out the type itself. Different style, same idea."),
("b37","Variables and input","Variables often store input. Name equals input, with a prompt. The user types Asha, and the box called name now holds Asha. Then print, hello, and the name. Input, process, output, from last video."),
("b38","A small program","A small example. Price equals two hundred. Quantity equals three. Total equals price times quantity. Print the total. Six hundred. Four variables, one tiny program, and you can change any value and run it again."),
("b39","Swapping two boxes","A fun puzzle. How do you swap two variables? A holds red. B holds blue. If you copy A into B, red is lost. So use a third box. Save red in temp, put blue in A, then temp into B. Swapped."),
("b40","Mistake: not created","Now, common mistakes. Mistake one, using a variable before creating it. Print score, when score does not exist, gives a name error. Create it first, then use it."),
("b41","Mistake: typos","Mistake two, typos. You create user age, and later write user ag. The computer sees a new, unknown name. Good editors underline these for you. Copy names, or let autocomplete type them."),
("b42","Mistake: mixing types","Mistake three, mixing types. Joining the text, age colon, with the number twenty five causes a type error. Convert the number to text first. Read the error message. It names the types."),
("b43","Good habits","Good habits. Pick clear names. Use the right type for the job. Create variables near where you use them. Do not reuse one variable for many meanings. And keep constants in capital letters."),
("b44","Everywhere","Variables are everywhere. A game keeps score, lives, and level. A shop keeps price, stock, and cart. A weather app keeps temperature, city, and humidity. Every app is a set of named values, being updated."),
("b45","Myths","Two myths. Myth one, a variable is like x in maths, a hidden mystery to solve. No, it is simply a labelled box. Myth two, you must memorise many types. No, four basic types cover most of your work."),
("b46","Quiz time","Quiz time. Question one. What is a variable? Question two. Name the four basic data types. Question three. What does the text five plus the text five give? Pause, and think."),
("b47","Quiz answers","Answers. One, a named box that stores a value. Two, integer, float, string, and boolean. Three, five five, because joining text is not adding numbers. Well done."),
("b48","Recap and subscribe","Let's recap. A variable is a named box in memory. Assign with equals, and change it any time. Every value has a type, integer, float, string, or boolean. Convert types when needed. Please like, and subscribe. Next, operators and conditions, where programs start making decisions."),
]
CTA="Want the full story, in detail? Watch my video, Variables and Data Types, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What is a variable?","What is a variable, in simple words?"),
("r1b","A labelled box","Think of a labelled box. The label is the name."),
("r1c","Name and value","Inside the box sits a value. A box called age holds twenty five."),
("r1d","Change it","A variable can change. Put in a new value, and the old one is replaced."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Four data types","The four basic data types, in thirty seconds."),
("r2b","Integer and float","An integer is a whole number, like twenty five. A float has a decimal point, like nineteen point ninety nine."),
("r2c","String and boolean","A string is text in quotes. A boolean is true or false."),
("r2d","Remember","Almost everything a program stores is built from these four."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Five plus five?","Why does five plus five sometimes give five five?"),
("r3b","Numbers add","Numbers add. Five plus five is ten."),
("r3c","Text joins","Text joins. The text five plus the text five is five five."),
("r3d","Types matter","Same plus sign, different type, different result."),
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
