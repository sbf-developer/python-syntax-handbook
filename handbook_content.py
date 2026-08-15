from html import escape


def c(value: str) -> str:
    return f'<font name="Courier" color="#B9481A">{escape(value, quote=False)}</font>'


def b(value: str) -> str:
    return f"<b>{value}</b>"


FRONT_MATTER = [
    ("p", "HOW TO USE THIS HANDBOOK", "ChapterKicker"),
    ("p", "Read Python as a language", "TOCHeading"),
    ("p", "Python becomes much easier when you stop seeing code as a wall of symbols and start seeing it as a small grammar. Every program is made from names, values, expressions, statements, and indented blocks. This book explains what each word and sign does, then shows how the pieces combine into real programs.", "Lead"),
    ("p", "The examples target modern Python 3.x and are written to be useful on current Python installations. The core language changes slowly; version-sensitive features are marked when they matter."),
    ("table", [
        ["Pass", "What you should be able to do"],
        ["1. Read", "Identify tokens, values, names, operators, statements, and blocks in any short Python program."],
        ["2. Trace", "Follow which object each name refers to and predict the next line that runs."],
        ["3. Build", "Write functions, data structures, modules, classes, tests, and small applications."],
        ["4. Reason", "Explain errors, mutability, scope, iteration, imports, types, and asynchronous code."],
    ], [34 * 2.83465, 468 - 34 * 2.83465]),
    ("note", "A useful habit", "Run the examples. Change one thing. Predict the result before you execute it. Programming knowledge becomes durable when your prediction and the interpreter disagree, because the disagreement tells you exactly what to investigate.", "tip"),
    ("h2", "The learning route"),
    ("p", f"Chapters 1-4 teach the grammar. Chapters 5-8 teach the tools used in almost every program. Chapters 9-12 explain how real projects are organized and how advanced Python works. Chapters 13-14 are the practical and reference sections."),
    ("p", f"You do not need to memorize every method. Learn the underlying patterns: {c('name = value')}, {c('if condition:')}, {c('for item in iterable:')}, {c('def function(...):')}, {c('try/except')}, and {c('with resource:')}. Most Python code is variation and combination of these forms."),
]


CHAPTERS = [
    ("chapter", "1", "The Python sentence", "The grammar of a program"),
    ("p", "Python source code is text, but it is not random text. The interpreter reads characters, groups them into tokens, parses those tokens into a structure, and executes that structure. Learning Python syntax means learning the small set of forms that the parser accepts and the rules that give those forms meaning.", "Lead"),
    ("h2", "1.1 The three layers: expressions, statements, and blocks"),
    ("p", f"An {b('expression')} produces a value. A {b('statement')} performs an action or controls execution. A {b('block')} is a group of statements with the same indentation. The distinction is the foundation of Python grammar."),
    ("table", [
        ["Layer", "Question", "Examples"],
        ["Expression", "What value does this represent?", f"{c('2 + 3')}, {c('user.name')}, {c('make_report()')}"],
        ["Statement", "What should the program do now?", f"{c('x = 5')}, {c('return result')}, {c('import math')}"],
        ["Block / suite", "Which statements belong together?", f"{c('if ready:')}, followed by indented statements"],
    ], [31 * 2.83465, 60 * 2.83465, 487 - 91 * 2.83465]),
    ("code", '''if temperature > 20:          # statement header
    message = "warm"           # indented block statement
else:
    message = "cool"

print(message)                   # another statement''', "One program, several grammar layers"),
    ("note", "Read the colon", f"In forms such as {c('if')}, {c('for')}, {c('def')}, {c('class')}, {c('try')}, and {c('with')}, the colon introduces the suite that follows. The indentation tells Python exactly where that suite ends.", "remember"),
    ("h2", "1.2 Whitespace is structure"),
    ("p", f"Python uses indentation instead of braces to group blocks. Four spaces is the normal convention. Tabs and spaces should not be mixed in the same indentation structure. A blank line can make code easier to read, but it does not normally change execution."),
    ("code", '''# The indentation is part of the meaning.
if authenticated:
    print("Welcome")
    load_dashboard()

print("This runs after the if block")'''),
    ("table", [
        ["Sign / form", "Meaning", "Example"],
        ["newline", "Usually ends a simple statement", f"{c('x = 1')} then the next statement"],
        [":", "Starts an indented suite, or separates parts of a literal", c('if ok:') + " and " + c('{"name": "Ada"}')],
        ["indentation", "Groups statements into a block", f"{c('    do_work()')}"],
        [";", "Places simple statements on one physical line", f"{c('x = 1; y = 2')}"],
        ["\\", "Explicitly continues a physical line", c("total = a + " + chr(92))],
        ["() [] {}", "Grouping, calls, indexing, collections, and multiline expressions", f"{c('(a + b)')}, {c('items[0]')}, {c('{1, 2}')}"],
    ], [35 * 2.83465, 66 * 2.83465, 487 - 101 * 2.83465], True, True),
    ("note", "Prefer implicit continuation", f"Inside parentheses, brackets, and braces, Python automatically allows a line break. This is usually clearer than a backslash: {c('total = (first + second + third)')}.", "tip"),
    ("h2", "1.3 Comments, identifiers, and keywords"),
    ("p", f"A comment starts with {c('#')} and continues to the end of the physical line. An {b('identifier')} is a name you give to a variable, function, class, module, or other object. It may contain letters, digits, and underscores, but it cannot start with a digit and it is case-sensitive."),
    ("code", '''# These are different names.
score = 10
Score = 20
student_score = score + 5

# Good names explain the role of a value.
maximum_retries = 3'''),
    ("table", [
        ["Name form", "Usual meaning"],
        ["lowercase_with_underscores", "Variables, functions, modules, and ordinary attributes."],
        ["CapWords", "Classes, for example UserAccount or FileReader."],
        ["_name", "Non-public by convention; it is still accessible."],
        ["__name__", "A dunder name with a special language or library meaning."],
        ["__name", "Name-mangled inside a class to reduce accidental collisions."],
    ], [55 * 2.83465, 487 - 55 * 2.83465]),
    ("p", f"Python has reserved keywords such as {c('if')}, {c('for')}, {c('def')}, {c('class')}, {c('return')}, and {c('try')}. They cannot be used as ordinary identifiers. Modern Python also has contextual or soft keywords, including {c('match')}, {c('case')}, and {c('type')}, whose special meaning depends on where they appear."),
    ("h2", "1.4 Literals: writing values directly"),
    ("p", "A literal is a value written directly in source code. Literal syntax is the vocabulary of Python data."),
    ("table", [
        ["Kind", "Examples", "What it creates"],
        ["Integer", f"{c('0')}, {c('42')}, {c('0b1010')}, {c('0xFF')}", "An int object."],
        ["Float", f"{c('3.14')}, {c('1e6')}", "A floating-point number."],
        ["Complex", f"{c('2 + 3j')}", "A complex number."],
        ["String", c('"hello"') + ", " + c("'''multi-line'''"), "A str object."],
        ["Bytes", f"{c('b\"raw bytes\"')}", "An immutable bytes object."],
        ["Boolean / null", f"{c('True')}, {c('False')}, {c('None')}", "Truth values or the absence of a value."],
        ["Collections", c('[1, 2]') + ", " + c('(1, 2)') + ", " + c('{1, 2}') + ", " + c('{"a": 1}'), "list, tuple, set, or dict objects."],
    ], [33 * 2.83465, 70 * 2.83465, 487 - 103 * 2.83465], True, True),
    ("h2", "1.5 The signs of Python"),
    ("table", [
        ["Sign", "Core job", "Example"],
        ["=", "Bind a name to a value; also separates keyword arguments", f"{c('x = 4')}, {c('print(x=4)')}"],
        ["== != < <= > >=", "Compare values", f"{c('age >= 18')}"],
        ["+ - * / // % **", "Arithmetic; some are overloaded by objects", f"{c('total // 60')}"],
        ["and or not", "Boolean logic and short-circuit evaluation", f"{c('ready and run()')}"],
        ["is / is not", "Compare object identity", f"{c('value is None')}"],
        ["in / not in", "Test membership", f"{c('name in users')}"],
        [". [ ] ( )", "Attribute access, indexing, slicing, calls, and grouping", f"{c('user.name')}, {c('items[1:3]')}, {c('f(x)')}"],
        ["@", "Decorator syntax or matrix multiplication", f"{c('@login_required')}, {c('A @ B')}"],
        [":", "Blocks, slices, dict entries, annotations, and more", f"{c('for x in xs:')}, {c('xs[1:4]')}"],
        ["->", "Function return annotation", f"{c('def area(r) -> float:')}"],
        ["...", "Ellipsis object; also a placeholder in stubs or slicing", f"{c('...')}"],
    ], [35 * 2.83465, 68 * 2.83465, 487 - 103 * 2.83465], True, True),
    ("summary", [
        "Expressions produce values; statements perform actions; indentation groups statements.",
        "A colon starts a block in compound statements, but also appears in slices, dictionaries, and annotations.",
        "Names are case-sensitive bindings to objects, not typed boxes that permanently contain one kind of value.",
    ]),

    ("chapter", "2", "Names, objects, and types", "What Python values really are"),
    ("p", "Python is dynamically typed, but it is not type-free. Every value is an object with a type. Names point to objects, and the same name may later be rebound to an object of another type.", "Lead"),
    ("h2", "2.1 Assignment is binding"),
    ("p", f"The statement {c('x = 10')} does not create a permanent integer-shaped box called {c('x')}. It evaluates {c('10')}, creates or reuses an integer object, and binds the name {c('x')} to that object. Reassignment changes the binding."),
    ("code", '''value = 10
print(type(value).__name__)   # int

value = "ten"
print(type(value).__name__)   # str''', "Names can be rebound"),
    ("p", f"Multiple names may refer to the same object. The operators {c('is')} and {c('id()')} concern identity; {c('==')} concerns value equality. Use identity tests mainly for singletons such as {c('None')}.") ,
    ("code", '''a = [1, 2]
b = a
b.append(3)

print(a)       # [1, 2, 3]
print(a is b)  # True
print(a == b)  # True'''),
    ("h2", "2.2 Mutable and immutable objects"),
    ("p", "An immutable object cannot be changed after it is created. Integers, floats, booleans, strings, bytes, and tuples are normally immutable. Lists, dictionaries, sets, and most user-defined objects are mutable. A tuple can still contain a mutable object, so immutability is about the tuple container itself, not every object reachable from it."),
    ("table", [
        ["Type", "Mutable?", "Typical use"],
        ["int, float, bool, complex", "No", "Numbers and flags."],
        ["str, bytes", "No", "Text and raw byte sequences."],
        ["tuple, range", "No", "Fixed records and efficient ranges."],
        ["list", "Yes", "Ordered collection that changes."],
        ["dict", "Yes", "Key-value lookup."],
        ["set", "Yes", "Unique items and set operations."],
        ["frozenset", "No", "Hashable set-like value."],
    ], [48 * 2.83465, 26 * 2.83465, 487 - 74 * 2.83465]),
    ("note", "The mutable default trap", f"Do not use a list or dictionary as a function default when you intend a fresh object per call. Defaults are evaluated once, when the function is defined. Use {c('None')} as a sentinel and create the object inside the function.", "warning"),
    ("code", '''def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items'''),
    ("h2", "2.3 Truthiness and None"),
    ("p", f"In a condition, Python asks whether an object is truthy. {c('False')}, {c('None')}, numeric zero, and empty collections are falsey. Most other objects are truthy unless their class defines a falsey length or boolean value. {c('None')} means that no value is present; it is not the same as {c('0')}, {c('False')}, or an empty string."),
    ("code", '''values = [None, 0, 0.0, "", [], [1]]
for value in values:
    print(bool(value))

result = find_user()
if result is None:
    print("No user found")'''),
    ("h2", "2.4 Built-in scalar types"),
    ("h3", "Numbers"),
    ("p", f"{c('int')} has arbitrary-precision integers. {c('float')} is usually a binary floating-point value, so decimal fractions such as 0.1 may not be represented exactly. Use {c('decimal.Decimal')} for many financial calculations and {c('fractions.Fraction')} for exact rational arithmetic."),
    ("code", '''print(2 ** 10)          # exponentiation
print(7 / 2)            # 3.5, true division
print(7 // 2)           # 3, floor division
print(7 % 2)            # 1, remainder
print(round(2.675, 2))  # binary floating-point detail'''),
    ("h3", "Strings and bytes"),
    ("p", f"A {c('str')} is Unicode text. A {c('bytes')} object is a sequence of integers from 0 to 255. Convert between them explicitly with {c('encode')} and {c('decode')}; do not silently mix text and raw bytes."),
    ("code", '''text = "cafe"
data = text.encode("utf-8")
same_text = data.decode("utf-8")

print(data)       # b'cafe'
print(same_text)   # cafe'''),
    ("h2", "2.5 The main collection types"),
    ("table", [
        ["Type", "Order", "Duplicates", "Lookup idea"],
        ["list", "Insertion order", "Allowed", "Index or scan."],
        ["tuple", "Insertion order", "Allowed", "Index or scan; fixed container."],
        ["dict", "Insertion order", "Keys unique", "Hash key lookup."],
        ["set", "Not a positional sequence", "Removed", "Hash membership."],
        ["range", "Arithmetic sequence", "Conceptually", "Compute values without storing all."],
    ], [28 * 2.83465, 44 * 2.83465, 35 * 2.83465, 487 - 107 * 2.83465]),
    ("code", '''items = ["a", "b", "a"]
record = ("Ada", 36)
user = {"name": "Ada", "active": True}
tags = {"python", "code", "python"}

print(items[0])
print(user["name"])
print("code" in tags)'''),
    ("summary", [
        "A name is a binding to an object. The object carries its type and value.",
        "Mutation changes an object; reassignment changes which object a name refers to.",
        "Use == for value equality and is mainly for identity tests such as value is None.",
    ]),

    ("chapter", "3", "Expressions and operators", "How Python computes"),
    ("p", "An expression can be as small as a literal or as large as a nested function call with comprehensions and conditional logic. Python evaluates expressions according to precedence, then calls object protocols such as addition, comparison, indexing, and iteration.", "Lead"),
    ("h2", "3.1 Arithmetic and overloaded operators"),
    ("p", f"The familiar arithmetic signs work on numbers, but many Python types define their own meaning. {c(chr(34) + 'a' + chr(34) + ' + ' + chr(34) + 'b' + chr(34))} concatenates strings, {c('[1] + [2]')} joins lists, and {c('3 * "ha"')} repeats a string. This is operator overloading through special methods such as {c('__add__')} and {c('__mul__')}.") ,
    ("table", [
        ["Operator", "Meaning for numbers", "Other common meanings"],
        ["+", "Addition", "String/list concatenation; unary positive."],
        ["-", "Subtraction", "Unary negation."],
        ["*", "Multiplication", "String/list repetition; unpacking in calls and literals."],
        ["/", "True division", "Usually returns float for numeric values."],
        ["//", "Floor division", "Works for custom numeric types."],
        ["%", "Remainder", "String formatting in older code; avoid mixing styles."],
        ["**", "Exponentiation", "Right-associative: a ** b ** c means a ** (b ** c)."],
        ["@", "Matrix multiplication", "Used by numerical libraries."],
    ], [25 * 2.83465, 47 * 2.83465, 487 - 72 * 2.83465]),
    ("code", '''print(2 + 3 * 4)      # 14, multiplication first
print((2 + 3) * 4)    # 20, parentheses first
print("ha" * 3)       # hahaha
print([1, 2] + [3])    # [1, 2, 3]'''),
    ("h2", "3.2 Comparisons and chained comparisons"),
    ("p", f"Comparison operators produce {c('True')} or {c('False')}. Python also supports chained comparisons, which are readable and evaluate the middle expression only as needed. Equality may be customized by a class; ordering may be unsupported or domain-specific."),
    ("code", '''age = 24
print(18 <= age < 65)

left = 1
middle = 2
right = 3
print(left < middle < right)  # same idea as left < middle and middle < right'''),
    ("h2", "3.3 Boolean logic and short-circuiting"),
    ("p", f"{c('not')} returns a boolean. {c('and')} and {c('or')} short-circuit and return one of their operands, not necessarily a boolean. {c('A and B')} returns {c('A')} if A is falsey; otherwise it evaluates and returns B. {c('A or B')} returns A if it is truthy; otherwise it returns B."),
    ("code", '''name = user.get("name") or "anonymous"

if user is not None and user.is_active():
    send_message(user)

value = [] or ["fallback"]
print(value)  # ['fallback']'''),
    ("note", "Do not confuse and/or with if/else", f"Use {c('x or default')} when falsey values should trigger the default. If zero or an empty string are valid values, test explicitly instead of using truthiness.", "warning"),
    ("h2", "3.4 Assignment expressions and unpacking"),
    ("p", f"The ordinary assignment statement is not an expression, but {c(':=')} is an assignment expression, often called the walrus operator. It binds a name and produces the bound value. Use it when it removes duplicate work, not merely to make code shorter."),
    ("code", '''if (length := len(message)) > 80:
    print(f"Message is too long: {length}")

first, second = [10, 20]
head, *middle, tail = range(6)
print(head, middle, tail)  # 0 [1, 2, 3, 4] 5'''),
    ("p", f"The {c('*')} and {c('**')} signs have several roles. In a call, {c('*items')} expands positional arguments and {c('**options')} expands keyword arguments. In a literal or assignment, they unpack an iterable or mapping."),
    ("h2", "3.5 Conditional expressions, lambdas, and precedence"),
    ("code", '''status = "adult" if age >= 18 else "minor"

double = lambda number: number * 2
print(double(4))

result = a + b * c       # b * c happens first
result = (a + b) * c     # parentheses override precedence'''),
    ("p", "Use parentheses when they improve a reader's confidence, even when precedence technically makes them unnecessary. The simplified precedence ladder below covers everyday code from tightest binding to loosest."),
    ("table", [
        ["Tight -> loose", "Operators / forms"],
        ["1", f"Calls, indexing, slicing, attribute access: {c('f(x)')}, {c('items[0]')}, {c('obj.name')}"],
        ["2", f"Exponentiation: {c('**')}"],
        ["3", f"Unary signs and bitwise not: {c('+x')}, {c('-x')}, {c('~x')}"],
        ["4", f"Multiply, matrix multiply, divide, floor divide, remainder: {c('* @ / // %')}"],
        ["5", f"Add and subtract: {c('+ -')}"],
        ["6", f"Shifts and bitwise operations: {c('<< >> & ^ |')}"],
        ["7", f"Comparisons, membership, identity: {c('< <= == != in is')}"],
        ["8-10", f"{c('not')}, then {c('and')}, then {c('or')}"],
        ["11", f"Conditional expression: {c('a if condition else b')}"],
        ["12", f"Lambda and assignment expression: {c('lambda')}, {c(':=')}"],
    ], [23 * 2.83465, 487 - 23 * 2.83465], True, True),
    ("summary", [
        "Operators are syntax that calls protocols on objects; their meaning can be customized by a type.",
        "and/or short-circuit and return operands, while not returns a boolean.",
        "Parentheses are both a computation tool and a communication tool: use them to expose intent.",
    ]),

    ("chapter", "4", "Statements and control flow", "Making execution branch and repeat"),
    ("p", "Statements determine what runs, when it runs, and under which conditions. A compound statement has a header ending in a colon and a suite of indented statements.", "Lead"),
    ("h2", "4.1 if, elif, and else"),
    ("code", '''if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C or below"'''),
    ("p", f"Python checks conditions from top to bottom and executes at most one branch in an {c('if/elif/else')} chain. Conditions use truthiness, so a collection can be tested directly when that communicates the intent."),
    ("h2", "4.2 match and case"),
    ("p", f"Structural pattern matching uses {c('match')} and {c('case')}. It can compare a value, destructure sequences or mappings, bind names, and add a guard with {c('if')}. It is not simply a switch statement."),
    ("code", '''command = ("move", 3)

match command:
    case ("move", distance) if distance > 0:
        print(f"Move {distance}")
    case ("stop",):
        print("Stop")
    case _:
        print("Unknown command")'''),
    ("note", "The underscore pattern", f"In a {c('case')} pattern, {c('_')} matches anything without binding a value. Outside pattern matching, {c('_')} is just an ordinary identifier by convention.", "remember"),
    ("h2", "4.3 for loops and iterables"),
    ("p", f"A {c('for')} loop asks an iterable for values one at a time. It does not require an integer index and it works with lists, strings, dictionaries, files, generators, and user-defined iterables."),
    ("code", '''for index, name in enumerate(["Ada", "Grace"]):
    print(index, name)

scores = {"Ada": 95, "Grace": 99}
for name, score in scores.items():
    print(f"{name}: {score}")'''),
    ("h2", "4.4 while loops, break, continue, and loop else"),
    ("code", '''attempts = 0
while attempts < 3:
    attempts += 1
    if connection_is_ready():
        break
else:
    raise TimeoutError("Could not connect")'''),
    ("p", f"The {c('else')} suite on a loop runs only when the loop finishes normally, not when {c('break')} exits it. {c('continue')} skips to the next iteration. {c('pass')} does nothing and is useful as a syntactic placeholder while designing code."),
    ("h2", "4.5 try, except, else, finally"),
    ("code", '''try:
    number = int(user_input)
except ValueError as error:
    print(f"Not a whole number: {error}")
else:
    print(f"Accepted: {number}")
finally:
    close_input_stream()'''),
    ("p", f"{c('try')} protects code that may fail. {c('except')} handles selected exceptions. {c('else')} runs only if no exception occurred in the {c('try')} suite. {c('finally')} runs whether the operation succeeded or failed, so it is used for cleanup."),
    ("h2", "4.6 Other important statements"),
    ("table", [
        ["Statement", "Role", "Example"],
        ["return", "Exit a function and optionally send back a value.", c('return total')],
        ["yield", "Pause a generator and produce a value.", c('yield item')],
        ["raise", "Create or re-raise an exception.", c('raise ValueError("bad")')],
        ["assert", "Check a programmer assumption; can be disabled with optimization.", c('assert count >= 0')],
        ["with", "Enter and leave a context-managed resource safely.", c('with open(path) as file:')],
        ["del", "Remove a binding, item, slice, or attribute.", c('del cache[key]')],
        ["global", "Make a function name refer to a module-level binding.", c('global total')],
        ["nonlocal", "Make a nested function refer to an enclosing function binding.", c('nonlocal count')],
        ["import / from", "Load modules and bind names.", c('from pathlib import Path')],
    ], [25 * 2.83465, 80 * 2.83465, 487 - 105 * 2.83465], True, True),
    ("summary", [
        "Compound statements use a colon and indentation to define a suite.",
        "for iterates over values; while repeats while a condition is truthy.",
        "try/except/else/finally separates recovery, success-only behavior, and cleanup.",
    ]),

    ("chapter", "5", "Functions", "Reusable behavior and the call protocol"),
    ("p", "A function packages behavior behind a name. In Python, functions are objects: you can store them, pass them to other functions, return them, and decorate them. The difficult part is usually not writing def; it is understanding parameter binding, scope, and lifetime.", "Lead"),
    ("h2", "5.1 The anatomy of def"),
    ("code", '''def describe(name: str, /, age: int = 0, *tags: str,
             active: bool = True, **metadata: object) -> str:
    """Return one readable description."""
    label = "active" if active else "inactive"
    return f"{name}, {age} ({label}), tags={tags}"

text = describe("Ada", 36, "math", "programming", active=True)''', "One function declaration, many parameter kinds"),
    ("table", [
        ["Part", "Meaning"],
        ["def", "Starts a function definition statement."],
        ["describe", "The function's name."],
        ["name: str", "A positional-or-keyword parameter with an annotation."],
        ["/", "Parameters before this marker are positional-only."],
        ["age = 0", "A parameter with a default value."],
        ["*tags", "Collects extra positional arguments into a tuple."],
        ["active = True", "A keyword-only parameter after *args."],
        ["**metadata", "Collects extra keyword arguments into a dictionary."],
        ["-> str", "A return annotation; it does not enforce the return type."],
        ["return", "Ends execution and sends a value to the caller."],
    ], [41 * 2.83465, 487 - 41 * 2.83465], True, True),
    ("h2", "5.2 How arguments bind to parameters"),
    ("p", f"Arguments are values supplied by the caller. Parameters are names in the function definition. Python first matches positional arguments, then keyword arguments, while enforcing rules about duplicates, missing required parameters, and unexpected names."),
    ("code", '''def connect(host, port=443, *, secure=True):
    return host, port, secure

connect("example.com")
connect("example.com", 8443)
connect("example.com", secure=False)

values = ("example.com", 443)
options = {"secure": True}
connect(*values, **options)'''),
    ("p", f"The star in a function signature is syntax. The star in a call is unpacking syntax. They are related but not the same operation."),
    ("h2", "5.3 Scope: LEGB"),
    ("p", f"When Python resolves a name, it searches {b('L')}ocal, {b('E')}nclosing, {b('G')}lobal, and {b('B')}uilt-in scopes. Assignment inside a function normally creates a local binding. {c('global')} and {c('nonlocal')} change that rule explicitly."),
    ("code", '''tax_rate = 0.25

def price_with_tax(price):
    # tax_rate is read from the global scope.
    return price * (1 + tax_rate)

def make_counter():
    count = 0
    def next_count():
        nonlocal count
        count += 1
        return count
    return next_count

counter = make_counter()
print(counter(), counter())  # 1 2'''),
    ("note", "The unbound local error", f"If a function assigns to a name anywhere in its body, Python treats that name as local throughout the function unless you declare it {c('global')} or {c('nonlocal')}. Reading it before the local assignment raises {c('UnboundLocalError')}.", "warning"),
    ("h2", "5.4 Closures and late binding"),
    ("p", "A closure is a function that remembers names from an enclosing scope. The remembered binding is looked up when the inner function runs, which creates a common late-binding surprise in loops."),
    ("code", '''functions = []
for number in range(3):
    functions.append(lambda: number)

print([function() for function in functions])  # [2, 2, 2]

# Capture the current value with a default argument.
functions = [lambda number=number: number for number in range(3)]
print([function() for function in functions])  # [0, 1, 2]'''),
    ("h2", "5.5 Decorators"),
    ("p", f"A decorator is a callable that receives a function and returns a replacement or wrapped function. The {c('@decorator')} line is shorthand for rebinding the function after definition. Use {c('functools.wraps')} so the wrapper keeps useful metadata such as the original name and docstring."),
    ("code", '''from functools import wraps
from time import perf_counter

def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = function(*args, **kwargs)
        print(f"took {perf_counter() - start:.4f}s")
        return result
    return wrapper

@timed
def compute():
    return sum(range(1000))'''),
    ("h2", "5.6 Recursion and first-class functions"),
    ("code", '''def apply_twice(function, value):
    return function(function(value))

def increment(value):
    return value + 1

print(apply_twice(increment, 10))  # 12'''),
    ("p", f"Prefer ordinary loops for simple repetition. Recursion is useful when the problem is naturally recursive, such as walking a tree, but Python's recursion depth is limited and recursion is not automatically optimized into a loop."),
    ("summary", [
        "Functions are objects and calls bind arguments to parameter names according to explicit rules.",
        "Annotations document intent and support tools; Python normally does not enforce them at runtime.",
        "Scope is lexical: local, enclosing, global, built-in. Use global/nonlocal sparingly and deliberately.",
    ]),

    ("chapter", "6", "Collections and iteration", "Working with many values"),
    ("p", "Python's collection APIs are built around a few protocols: sequence access, mapping lookup, membership, iteration, hashing, and context management. Once you understand the protocols, built-in collections and custom objects feel consistent.", "Lead"),
    ("h2", "6.1 Lists, tuples, and slicing"),
    ("code", '''items = ["a", "b", "c", "d", "e"]

print(items[0])       # first item
print(items[-1])      # last item
print(items[1:4])     # start included, stop excluded
print(items[::2])     # every second item
print(items[::-1])    # reversed copy

items.append("f")
items[0] = "A"'''),
    ("p", f"A slice has the form {c('sequence[start:stop:step]')}. Start is included, stop is excluded, and any part may be omitted. A slice creates a new sequence for lists; it does not deep-copy nested objects."),
    ("table", [
        ["Operation", "List example", "Effect"],
        ["append", c('items.append(x)'), "Add one item at the end."],
        ["extend", c('items.extend(xs)'), "Add each item from an iterable."],
        ["insert", c('items.insert(i, x)'), "Insert before index i."],
        ["remove", c('items.remove(x)'), "Remove the first equal value; raises if absent."],
        ["pop", c('items.pop()'), "Remove and return an item."],
        ["sort", c('items.sort(key=..., reverse=...)'), "Sort in place and return None."],
        ["sorted", c('sorted(items)'), "Return a new sorted list."],
    ], [23 * 2.83465, 75 * 2.83465, 487 - 98 * 2.83465], True, True),
    ("note", "Methods that mutate usually return None", f"Operations such as {c('list.sort()')}, {c('list.append()')}, and {c('dict.update()')} change the object in place. They do not return the changed collection, so assigning their result is usually a bug.", "warning"),
    ("h2", "6.2 Dictionaries and sets"),
    ("code", '''person = {"name": "Ada", "age": 36}
person["role"] = "engineer"

for key, value in person.items():
    print(key, value)

tags = {"python", "data"}
tags.add("web")
print("python" in tags)
print(tags | {"ai"})             # union
print(tags & {"web", "ai"})      # intersection'''),
    ("p", "Dictionary keys must be hashable. Immutable values such as strings, numbers, and tuples of hashable values can usually be keys. Lists and dictionaries are unhashable because they can change."),
    ("h2", "6.3 Comprehensions"),
    ("p", f"A comprehension builds a collection from an iterable in one expression. The general shape is {c('[expression for item in iterable if condition]')}. Use it for a clear transformation or filter; use a normal loop when the logic becomes multi-step."),
    ("code", '''squares = [number * number for number in range(6)]
even_squares = [number * number for number in range(10)
                if number % 2 == 0]

lengths = {word: len(word) for word in ["Python", "code"]}
unique_lengths = {len(word) for word in ["a", "bb", "cc"]}
total = sum(number for number in range(100) if number % 3 == 0)'''),
    ("p", f"Comprehensions have their own iteration scope in modern Python, so the loop variable normally does not leak into the surrounding scope. A generator expression in parentheses is lazy and is often ideal for functions such as {c('sum')}, {c('any')}, and {c('all')}.") ,
    ("h2", "6.4 The iterator protocol"),
    ("p", f"An iterable can produce an iterator with {c('iter(value)')}. An iterator produces the next value with {c('next(iterator)')} and raises {c('StopIteration')} when it is exhausted. The {c('for')} statement hides this protocol."),
    ("code", '''numbers = iter([10, 20])
print(next(numbers))  # 10
print(next(numbers))  # 20

try:
    print(next(numbers))
except StopIteration:
    print("No more values")'''),
    ("h2", "6.5 Generators and yield"),
    ("code", '''def countdown(start):
    current = start
    while current:
        yield current
        current -= 1

for value in countdown(3):
    print(value)  # 3, then 2, then 1'''),
    ("p", f"Calling a generator function does not run its body immediately. It returns a generator object. Each {c('next')} resumes execution until the next {c('yield')}. This makes generators useful for large files, streams, pipelines, and infinite sequences."),
    ("h2", "6.6 Sorting and key functions"),
    ("code", '''users = [
    {"name": "Ada", "age": 36},
    {"name": "Grace", "age": 28},
]

by_age = sorted(users, key=lambda user: user["age"])
by_name = sorted(users, key=lambda user: user["name"].lower())'''),
    ("p", f"{c('key=')} tells sorting how to derive a comparison value. Python's sort is stable: items with equal keys keep their original order. For repeated lookups, consider {c('operator.itemgetter')} or precomputed keys."),
    ("summary", [
        "Choose list, tuple, dict, set, or range according to the operation you need, not only the shape of the data.",
        "Comprehensions express simple map/filter logic; generators express lazy pipelines.",
        "The for statement is powered by the iterator protocol, which you can implement for your own classes.",
    ]),

    ("chapter", "7", "Text, files, and data", "Moving information in and out"),
    ("p", "Programs become useful when they can read input, transform it, and produce output. Python separates text from bytes, encourages explicit encodings, and uses context managers to make resource cleanup reliable.", "Lead"),
    ("h2", "7.1 Strings and escaping"),
    ("code", r'''single = 'It\'s fine'
double = "She said \"hello\""
multiline = """A string
can span several lines."""
raw = r"C:\new\folder"

print("line one\nline two")'''),
    ("p", f"Strings may use single, double, or triple quotes. A backslash begins an escape such as {c('\\n')} for newline or {c('\\t')} for tab. A raw string suppresses most backslash escaping, which is convenient for regular expressions and Windows paths. Raw strings still cannot end with one unmatched backslash."),
    ("h2", "7.2 f-strings and the format mini-language"),
    ("code", '''name = "Ada"
score = 0.9375

message = f"{name} scored {score:.1%}"
table_row = f"| {name:<10} | {score:>7.3f} |"
debug = f"{score = }"'''),
    ("p", "Inside an f-string, braces contain an expression. After a colon comes a format specification: width, alignment, precision, type, and other options. Double braces " + c("{{") + " and " + c("}}") + " produce literal braces."),
    ("table", [
        ["Spec", "Meaning", "Example"],
        [".2f", "Two digits after the decimal point", c('f"{price:.2f}"')],
        [",", "Thousands separator", c('f"{count:,}"')],
        [":<10", "Left align in width 10", c('f"{name:<10}"')],
        [":>10", "Right align in width 10", c('f"{name:>10}"')],
        [":^10", "Center in width 10", c('f"{name:^10}"')],
        ["!r", "Use repr-style conversion", c('f"{value!r}"')],
    ], [26 * 2.83465, 63 * 2.83465, 487 - 89 * 2.83465], True, True),
    ("h2", "7.3 Files and pathlib"),
    ("code", '''from pathlib import Path

path = Path("notes.txt")
path.write_text("first line\n", encoding="utf-8")

with path.open(encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())

for child in Path("data").glob("*.csv"):
    print(child.name)'''),
    ("p", f"Use {c('with')} around files so they close even if an exception occurs. {c('pathlib.Path')} provides readable, cross-platform path operations. Prefer it over hand-built strings such as {c('folder + "/" + filename')} ."),
    ("note", "Always choose an encoding", f"For portable text files, write {c('encoding="utf-8"')} explicitly. The machine's default encoding may differ across operating systems.", "tip"),
    ("h2", "7.4 JSON, CSV, and structured data"),
    ("code", '''import json

payload = {"name": "Ada", "skills": ["math", "code"]}
text = json.dumps(payload, indent=2)
restored = json.loads(text)

with open("payload.json", "w", encoding="utf-8") as file:
    json.dump(payload, file, indent=2)'''),
    ("p", f"JSON represents a limited set of data shapes: objects, arrays, strings, numbers, booleans, and null. Python dictionaries become JSON objects, lists become arrays, {c('None')} becomes {c('null')}, and tuples are usually encoded as arrays."),
    ("code", '''import csv

with open("people.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"])'''),
    ("h2", "7.5 Regular expressions and shell boundaries"),
    ("code", r'''import re

match = re.search(r"\b[A-Z][a-z]+\b", "Hello world")
if match:
    print(match.group())'''),
    ("p", f"Regular expressions are a compact pattern language. Use them when a pattern is genuinely textual and structured parsing is not clearer. When calling the operating system, prefer {c('subprocess.run')} with a list of arguments and avoid passing untrusted text through a shell."),
    ("summary", [
        "Text is Unicode str; raw data is bytes. Encode and decode at boundaries.",
        "f-strings combine expressions with a format specification for readable output.",
        "Use pathlib and context managers for files, and treat external input as untrusted data.",
    ]),

    ("chapter", "8", "Errors, debugging, and tests", "Turning failures into information"),
    ("p", "A syntax error means Python cannot parse the program. A runtime exception means the program parsed but an operation failed. A logic error means the program ran but produced the wrong result. Good Python practice treats each category differently.", "Lead"),
    ("h2", "8.1 Reading a traceback"),
    ("p", "Read a traceback from the bottom upward. The last line gives the exception type and message. The stack frames above it show the call path and point to the line that raised the error. The first frame is often where your program started, not where the defect is."),
    ("code", '''def average(values):
    return sum(values) / len(values)

average([])

# ZeroDivisionError: division by zero
# The traceback shows the call and the exact failing line.'''),
    ("table", [
        ["Category", "Typical examples", "First response"],
        ["Syntax", "SyntaxError, IndentationError", "Read the indicated line and the line before it; check delimiters and indentation."],
        ["Name / import", "NameError, UnboundLocalError, ModuleNotFoundError", "Check spelling, scope, package installation, and current working directory."],
        ["Type / value", "TypeError, ValueError, AttributeError", "Inspect the actual type and value at the failing boundary."],
        ["Index / key", "IndexError, KeyError", "Check collection length and whether the key is guaranteed."],
        ["I/O", "FileNotFoundError, PermissionError", "Check path, permissions, encoding, and external state."],
    ], [28 * 2.83465, 55 * 2.83465, 487 - 83 * 2.83465], True, True),
    ("h2", "8.2 Catch specific exceptions"),
    ("code", '''def parse_age(text):
    try:
        age = int(text)
    except (TypeError, ValueError) as error:
        raise ValueError("age must be a whole number") from error
    if age < 0:
        raise ValueError("age cannot be negative")
    return age'''),
    ("p", f"Catch the narrowest exception you can handle. Avoid a bare {c('except:')} or {c('except Exception:')} unless you immediately re-raise, log, or deliberately convert the failure. Exception chaining with {c('raise ... from ...')} preserves the original cause."),
    ("h3", "Custom exceptions"),
    ("code", '''class ConfigurationError(Exception):
    """The application configuration is invalid."""

def load_config(data):
    if "host" not in data:
        raise ConfigurationError("missing host")'''),
    ("h2", "8.3 EAFP, validation, and cleanup"),
    ("p", f"Python often favors {b('EAFP')}: try the operation and handle the expected failure. {b('LBYL')} means look before you leap by checking first. EAFP is useful when the check and operation could race or when the operation itself is the clearest test; LBYL is useful when failure is expensive or the condition is part of normal control flow."),
    ("code", '''# EAFP: attempt the lookup.
try:
    value = mapping[key]
except KeyError:
    value = default

# Cleanup belongs in a context manager or finally block.
with open("output.txt", "w", encoding="utf-8") as file:
    file.write("done")'''),
    ("h2", "8.4 Logging"),
    ("code", '''import logging

logger = logging.getLogger(__name__)

logger.debug("raw details: %r", payload)
logger.info("server started on port %s", port)
logger.warning("retrying request")
logger.exception("request failed")  # inside an except block'''),
    ("p", f"Logging records events with levels such as {c('DEBUG')}, {c('INFO')}, {c('WARNING')}, {c('ERROR')}, and {c('CRITICAL')}. Prefer logging parameters over eagerly formatted strings, because the logging system can decide whether a message should be emitted."),
    ("h2", "8.5 Tests"),
    ("code", '''# test_math.py
import unittest

def add_tax(price, rate):
    return price * (1 + rate)

class AddTaxTests(unittest.TestCase):
    def test_zero_rate(self):
        self.assertEqual(add_tax(100, 0), 100)

    def test_rate(self):
        self.assertAlmostEqual(add_tax(100, 0.25), 125)

if __name__ == "__main__":
    unittest.main()'''),
    ("p", f"A useful test isolates one behavior, uses a clear name, and checks a meaningful result. The standard library provides {c('unittest')}; many projects also use the external {c('pytest')} tool for a concise test style and rich plugins."),
    ("note", "Debugging loop", "Reproduce the failure. Reduce it to the smallest input. Inspect types and values. State what you expected. Change one thing. Run the smallest relevant test. Only then broaden the fix.", "remember"),
    ("summary", [
        "Separate parse failures, runtime exceptions, and logic errors.",
        "Catch exceptions you can handle, preserve causes, and use context managers for cleanup.",
        "Tests turn a guess about behavior into an executable statement that protects future changes.",
    ]),

    ("chapter", "9", "Modules, packages, and environments", "Turning scripts into projects"),
    ("p", "A module is a Python file that can be imported. A package is a directory that organizes modules. An environment is the interpreter plus installed dependencies used to run a project. Keeping these boundaries clear prevents many import and reproducibility problems.", "Lead"),
    ("h2", "9.1 Import forms"),
    ("code", '''import math
from pathlib import Path
import statistics as stats

print(math.sqrt(25))
print(Path("notes.txt"))
print(stats.mean([1, 2, 3]))'''),
    ("table", [
        ["Form", "What it binds", "Style note"],
        ["import module", "The module name", "Clear namespace; access as module.name."],
        ["import module as alias", "An alias", "Useful for long or conventional names."],
        ["from module import name", "A selected name", "Convenient; may hide where a name came from."],
        ["from module import *", "Many names", "Usually avoid; obscures dependencies and collisions."],
    ], [52 * 2.83465, 45 * 2.83465, 487 - 97 * 2.83465], True, True),
    ("p", f"Imports execute a module once per interpreter process and cache it in {c('sys.modules')}. Importing a module can therefore have side effects. Keep executable startup behavior behind a main guard."),
    ("h2", "9.2 The main guard"),
    ("code", '''def main():
    print("This runs when the file is executed as a script.")

if __name__ == "__main__":
    main()'''),
    ("p", f"When a file is executed directly, its {c('__name__')} is {c('__main__')}. When imported, {c('__name__')} is the module's import name. The guard makes a file both reusable and executable without running its command-line behavior during import."),
    ("h2", "9.3 A practical project layout"),
    ("code", '''my_project/
|-- pyproject.toml
|-- README.md
|-- src/
|   `-- my_project/
|       |-- __init__.py
|       |-- cli.py
|       `-- core.py
`-- tests/
    `-- test_core.py'''),
    ("p", f"The {c('src')} layout keeps the importable package separate from project metadata and tests. {c('__init__.py')} may be empty, but it can define a package API. Modern packaging configuration belongs in {c('pyproject.toml')} ."),
    ("code", '''[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "my-project"
version = "0.1.0"
requires-python = ">=3.11"''', "Minimal pyproject.toml idea"),
    ("h2", "9.4 Virtual environments and dependencies"),
    ("code", r'''python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install requests
python -m pip freeze > requirements.txt'''),
    ("p", f"A virtual environment gives a project an isolated interpreter and site-packages directory. Use {c('python -m pip')} so pip belongs to the interpreter you intend. Commit project configuration and dependency declarations, not the environment directory itself."),
    ("note", "Avoid import ambiguity", f"Do not name your own file {c('random.py')}, {c('json.py')}, {c('typing.py')}, or another standard-library module. Python may import your file instead of the real module.", "warning"),
    ("h2", "9.5 Relative imports and package design"),
    ("code", '''# src/my_project/cli.py
from .core import build_report
from . import __version__

def main():
    print(build_report())'''),
    ("p", f"A leading dot means a relative import inside the current package. Use absolute imports for public, stable paths and relative imports when they make an internal package relationship clearer. Avoid circular imports by keeping dependencies one-directional or moving shared definitions to a lower-level module."),
    ("summary", [
        "Modules are files, packages organize modules, and environments isolate dependencies.",
        "The main guard separates reusable definitions from script-only startup behavior.",
        "Use project metadata and a virtual environment to make execution reproducible.",
    ]),

    ("chapter", "10", "Classes and the data model", "Making your own objects"),
    ("p", "Classes define object behavior and structure. Python's object model is protocol-driven: instead of asking whether an object belongs to one exact class, code often asks whether it supports the operation it needs.", "Lead"),
    ("h2", "10.1 Class anatomy"),
    ("code", '''class User:
    platform = "web"          # class attribute

    def __init__(self, name, email):
        self.name = name          # instance attributes
        self.email = email

    def display_name(self):
        return self.name.title()

user = User("ada lovelace", "ada@example.com")
print(user.display_name())'''),
    ("p", f"{c('self')} is the conventional name for the instance passed to an instance method. Python does not insert it into the method definition automatically; it appears explicitly in the signature. The call {c('user.display_name()')} supplies the instance as the first argument behind the scenes."),
    ("table", [
        ["Attribute kind", "Stored on", "Access pattern"],
        ["Instance attribute", "One object", c('self.name')],
        ["Class attribute", "The class; shared unless shadowed", c('User.platform')],
        ["Method", "A function looked up through the class", c('user.display_name()')],
        ["Property", "A method exposed like an attribute", c('user.full_name')],
    ], [40 * 2.83465, 67 * 2.83465, 487 - 107 * 2.83465], True, True),
    ("h2", "10.2 Instance methods, class methods, and static methods"),
    ("code", '''class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def normalize(text):
        return text.strip().title()

user = User.from_text(" ada " )
print(User.normalize("grace"))'''),
    ("p", f"An instance method receives {c('self')}. A class method receives {c('cls')} and is often an alternate constructor. A static method receives neither automatically and is simply a function namespaced inside the class."),
    ("h2", "10.3 Properties"),
    ("code", '''class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9

temperature = Temperature(20)
print(temperature.fahrenheit)
temperature.fahrenheit = 212'''),
    ("p", f"A property lets an attribute-like interface perform computation or validation. Use it when the value conceptually behaves like state. Use a normal method when the operation is clearly an action or has expensive, surprising work."),
    ("h2", "10.4 Special methods and protocols"),
    ("table", [
        ["Special method", "Enables"],
        ["__init__", "Initialization after an instance is created."],
        ["__repr__ / __str__", "Developer representation / user-facing text."],
        ["__eq__ / __lt__", "Equality and ordering comparisons."],
        ["__hash__", "Hashing for dict keys and set members; must agree with equality."],
        ["__len__ / __bool__", "len(value) and truthiness."],
        ["__getitem__ / __setitem__", "Indexing and item assignment."],
        ["__iter__ / __next__", "Iteration and iterator behavior."],
        ["__enter__ / __exit__", "with statement context management."],
        ["__call__", "Calling an instance like a function."],
        ["__add__ / __mul__", "Operator behavior for + and *."],
    ], [45 * 2.83465, 487 - 45 * 2.83465], True, True),
    ("code", '''class Playlist:
    def __init__(self, tracks):
        self.tracks = list(tracks)

    def __len__(self):
        return len(self.tracks)

    def __iter__(self):
        return iter(self.tracks)

    def __repr__(self):
        return f"Playlist({self.tracks!r})"'''),
    ("h2", "10.5 Inheritance, composition, and super"),
    ("code", '''class Admin(User):
    def __init__(self, name, permissions):
        super().__init__(name)
        self.permissions = set(permissions)

    def can(self, action):
        return action in self.permissions'''),
    ("p", f"Inheritance means a subclass reuses or specializes behavior from a base class. {c('super()')} follows the method resolution order and calls the next implementation. Composition means storing other objects and delegating to them; it is often simpler and more flexible than a deep inheritance tree."),
    ("h2", "10.6 Dataclasses"),
    ("code", '''from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)

product = Product("Notebook", 12.5)
print(product)'''),
    ("p", f"{c('@dataclass')} generates common methods such as an initializer and representation from annotated fields. Use {c('default_factory')} for mutable defaults so each instance receives a fresh collection."),
    ("summary", [
        "Classes bundle data and behavior, but Python's protocols matter more than rigid class identity.",
        "Special methods connect your objects to built-in syntax such as len, iteration, indexing, with, and operators.",
        "Prefer small, composable classes and shallow inheritance when they make the domain clearer.",
    ]),

    ("chapter", "11", "Type hints and modern Python", "Making intent visible to tools"),
    ("p", "Type hints annotate names, parameters, and return values. They help readers, editors, linters, and static type checkers reason about a program. Unless a library explicitly validates them, annotations do not automatically change runtime behavior.", "Lead"),
    ("h2", "11.1 Basic annotations"),
    ("code", '''def greet(name: str, count: int = 1) -> str:
    return (f"Hello, {name}! " * count).strip()

names: list[str] = ["Ada", "Grace"]
scores: dict[str, float] = {"Ada": 98.5}
maybe_name: str | None = None'''),
    ("p", f"Modern built-in generics use forms such as {c('list[str]')} and {c('dict[str, float]')}. The union operator {c('|')} expresses alternatives, so {c('str | None')} means a string or the null value. Older code may use {c('typing.List')} and {c('typing.Optional')}; understand them, but prefer the modern forms when your supported Python version allows them."),
    ("h2", "11.2 Useful typing vocabulary"),
    ("table", [
        ["Tool", "Meaning", "Example"],
        ["TypeAlias / type", "Give a reusable name to a type expression.", c('type UserId = int')],
        ["TypedDict", "Describe dictionary keys and value types.", c('class User(TypedDict): ...')],
        ["Literal", "Restrict a value to specific constants.", c('Literal["draft", "published"]')],
        ["Protocol", "Describe behavior structurally: an object is valid if it has the needed members.", c('class SupportsClose(Protocol): ...')],
        ["TypeVar", "Create a type parameter shared across inputs and outputs.", c('T = TypeVar("T")')],
        ["Self", "Refer to the current class in fluent APIs.", c('def set_name(self, name) -> Self:')],
        ["Final / ClassVar", "Mark a binding as non-reassigned by convention / class-level.", c('MAX: Final = 10')],
    ], [33 * 2.83465, 82 * 2.83465, 487 - 115 * 2.83465], True, True),
    ("code", '''from typing import Protocol

class HasName(Protocol):
    name: str

def display(item: HasName) -> str:
    return item.name.upper()

# Any object with a compatible .name can be passed.'''),
    ("h2", "11.3 Static checking is a separate step"),
    ("p", f"A type checker such as {c('mypy')}, {c('pyright')}, or an editor's built-in analyzer reads annotations and reports suspicious uses. The interpreter still executes the code normally. Type hints are a design aid, not a substitute for tests or runtime validation at untrusted boundaries."),
    ("code", '''def total(prices: list[float]) -> float:
    return sum(prices)

prices = [10.0, 20.5]
print(total(prices))

# A checker can flag this before runtime:
# print(total(["not a price"]))'''),
    ("h2", "11.4 Type hints and runtime boundaries"),
    ("p", f"Validate data when it enters your program from JSON, users, files, or an API. A type annotation can say that a value should be an integer; it does not convert the string {c('"42"')} into {c('42')} or prove that an external payload is safe."),
    ("code", '''def parse_count(raw: object) -> int:
    if isinstance(raw, bool):
        raise ValueError("booleans are not counts")
    if isinstance(raw, int):
        return raw
    if isinstance(raw, str) and raw.isdigit():
        return int(raw)
    raise ValueError("count must be an integer")'''),
    ("summary", [
        "Annotations describe intended types; they are usually not runtime enforcement.",
        "Use protocols when the behavior matters more than the concrete class.",
        "Validate external data explicitly and use static checking to catch internal mismatches early.",
    ]),

    ("chapter", "12", "Concurrency and asynchronous Python", "Many tasks without confusing the model"),
    ("p", "Concurrency is about organizing multiple tasks. Parallelism is about running work at the same time. The right tool depends on whether the bottleneck is waiting for I/O or consuming CPU.", "Lead"),
    ("table", [
        ["Tool", "Good for", "Main idea"],
        ["Ordinary loop", "Small, sequential work", "Simple and often fast enough."],
        ["Threading", "Blocking I/O with thread-safe libraries", "Multiple threads share one process and memory."],
        ["asyncio", "Many cooperative I/O tasks", "Coroutines yield control at await points."],
        ["multiprocessing", "CPU-heavy work", "Separate processes can use multiple CPU cores."],
        ["concurrent.futures", "A high-level task pool", "Submit work to threads or processes and collect futures."],
    ], [38 * 2.83465, 70 * 2.83465, 487 - 108 * 2.83465], True, True),
    ("h2", "12.1 async def and await"),
    ("code", '''import asyncio

async def fetch_one(name):
    await asyncio.sleep(0.1)  # pretend to wait for I/O
    return f"received {name}"

async def main():
    results = await asyncio.gather(
        fetch_one("a"),
        fetch_one("b"),
    )
    print(results)

asyncio.run(main())'''),
    ("p", f"Calling an {c('async def')} function returns a coroutine object; it does not execute the body to completion immediately. {c('await')} pauses that coroutine while the event loop runs other ready work. An awaitable must eventually cooperate with the event loop."),
    ("h2", "12.2 Tasks, cancellation, and boundaries"),
    ("code", '''async def main():
    task = asyncio.create_task(fetch_one("background"))
    try:
        result = await task
        print(result)
    except asyncio.CancelledError:
        # Release resources and propagate cancellation when appropriate.
        raise'''),
    ("p", f"Cancellation is normal control flow in asynchronous programs. Do not swallow {c('CancelledError')} accidentally. Keep async code at clear I/O boundaries; do not call long blocking functions directly inside the event loop."),
    ("h2", "12.3 Choosing correctly"),
    ("code", '''# I/O-bound: threads can help when the library is blocking.
from concurrent.futures import ThreadPoolExecutor

# CPU-bound: processes avoid sharing one Python execution thread.
from concurrent.futures import ProcessPoolExecutor'''),
    ("note", "Do not make everything async", f"Async code is a coordination model, not a performance badge. If a task is short and sequential, a normal function is clearer. If a library is blocking, adding {c('async')} around it does not make the blocking operation non-blocking.", "warning"),
    ("summary", [
        "Use asyncio for many cooperative I/O tasks, threads for compatible blocking I/O, and processes for CPU-heavy work.",
        "async def creates coroutine functions; await gives control back to the event loop.",
        "Treat cancellation, timeouts, and resource cleanup as part of normal async design.",
    ]),

    ("chapter", "13", "Writing real Python", "From syntax to maintainable programs"),
    ("p", "Knowing the language is not the same as building a reliable program. Real Python is a set of decisions about boundaries, names, data flow, tests, errors, dependencies, and operational behavior.", "Lead"),
    ("h2", "13.1 A clean program shape"),
    ("code", '''from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Config:
    input_path: Path
    limit: int = 100

def load_lines(config: Config) -> list[str]:
    with config.input_path.open(encoding="utf-8") as file:
        return [line.rstrip() for line in file][:config.limit]

def main() -> None:
    config = Config(Path("data.txt"))
    for line in load_lines(config):
        print(line)

if __name__ == "__main__":
    main()''', "A small, testable program"),
    ("table", [
        ["Boundary", "Question to ask"],
        ["Input", "Where does data enter, and how is it validated?"],
        ["Core logic", "Can this calculation be tested without files, network, or global state?"],
        ["Output", "What does the caller need, and what should be logged?"],
        ["Configuration", "Can settings be changed without editing business logic?"],
        ["Failure", "Which errors can the caller recover from, and which should stop the program?"],
    ], [38 * 2.83465, 487 - 38 * 2.83465], True, True),
    ("h2", "13.2 Naming and style"),
    ("bullets", [
        f"Use nouns for data and verbs for actions: {c('user_count')} and {c('calculate_total')}.",
        "Prefer clear names over comments that explain obscure names.",
        "Keep functions focused enough that their purpose fits in one sentence.",
        "Use four spaces for indentation and follow the broad conventions of PEP 8.",
        "Avoid global mutable state, hidden side effects, and deeply nested conditionals.",
        f"Use explicit imports and avoid {c('from module import *')}.",
    ]),
    ("h2", "13.3 Performance without superstition"),
    ("p", f"First make the algorithm and data structure appropriate. A dictionary or set membership test is usually different from scanning a list. Use generators for streaming data, avoid repeated work, and measure before optimizing. {c('timeit')}, profilers, and memory tools turn performance arguments into evidence."),
    ("code", '''# Repeated membership checks: a set is often the right structure.
allowed_ids = {"a", "b", "c"}
accepted = [item for item in incoming if item in allowed_ids]

# Stream large input instead of loading every line at once.
with open("large.log", encoding="utf-8") as file:
    errors = (line for line in file if "ERROR" in line)
    first_error = next(errors, None)'''),
    ("h2", "13.4 Security habits"),
    ("table", [
        ["Risk", "Safer Python habit"],
        ["Untrusted code", "Never use eval or exec on user-controlled text."],
        ["Shell injection", "Use subprocess with an argument list; avoid shell=True for untrusted input."],
        ["Path traversal", "Resolve and validate paths before writing user-selected files."],
        ["Secrets", "Use environment or secret management; do not commit keys."],
        ["Unsafe serialization", "Do not unpickle untrusted data; use JSON or a validated format."],
        ["SQL injection", "Use parameterized queries, never string-concatenate user input into SQL."],
    ], [42 * 2.83465, 487 - 42 * 2.83465], True, True),
    ("h2", "13.5 A code review checklist"),
    ("bullets", [
        "Can a reader explain the data flow without executing the program?",
        "Are names, boundaries, and error messages specific?",
        "Are external inputs validated and encoded at the correct boundary?",
        "Do tests cover normal behavior, edge cases, and expected failures?",
        "Is cleanup reliable if an exception or cancellation occurs?",
        "Does the code depend on accidental ordering, global state, or a machine-specific path?",
        "Would a smaller function, simpler data structure, or standard-library tool make it clearer?",
    ]),
    ("summary", [
        "Put I/O at the edges and keep core logic easy to call and test.",
        "Choose clear names and data structures before chasing micro-optimizations.",
        "Security is part of ordinary Python design: inputs, paths, commands, serialization, secrets, and SQL all need boundaries.",
    ]),

    ("chapter", "14", "Reference: the Python map", "A compact lookup section"),
    ("p", "Use this chapter while writing code. It is deliberately dense: the earlier chapters explain the ideas; these tables help you find the exact sign, word, built-in, or protocol you need.", "Lead"),
    ("h2", "14.1 Keywords"),
    ("table", [
        ["Group", "Words"],
        ["Values", f"{c('True')}, {c('False')}, {c('None')}, {c('...')}"],
        ["Logic / membership", f"{c('and')}, {c('or')}, {c('not')}, {c('in')}, {c('is')}"],
        ["Branching / loops", f"{c('if')}, {c('elif')}, {c('else')}, {c('for')}, {c('while')}, {c('break')}, {c('continue')}, {c('pass')}"],
        ["Definitions", f"{c('def')}, {c('class')}, {c('lambda')}, {c('return')}, {c('yield')}"],
        ["Errors / cleanup", f"{c('try')}, {c('except')}, {c('finally')}, {c('raise')}, {c('assert')}, {c('with')}"],
        ["Imports / scope", f"{c('import')}, {c('from')}, {c('as')}, {c('global')}, {c('nonlocal')}"],
        ["Pattern matching", f"{c('match')}, {c('case')}, {c('_')}"],
        ["Other", f"{c('async')}, {c('await')}, {c('del')}"],
    ], [40 * 2.83465, 487 - 40 * 2.83465], True, True),
    ("note", "Soft keywords", f"Some words such as {c('match')}, {c('case')}, and {c('type')} have a special meaning only in particular grammar positions. This lets older code use them as ordinary names in other positions.", "tip"),
    ("h2", "14.2 Delimiters and signs"),
    ("table", [
        ["Sign", "Meaning"],
        ["#", "Comment to end of line."],
        ["()", "Grouping, function calls, tuples, generator expressions, and function parameters."],
        ["[]", "Lists, indexing, slicing, and list comprehensions."],
        ["{}", "Dictionaries, sets, and their comprehensions."],
        [",", "Separates values; a trailing comma can make a one-item tuple."],
        [":", "Starts suites; separates slice bounds, dict keys, annotations, and case patterns."],
        [".", "Attribute or module access."],
        [";", "Separates simple statements on one physical line; usually avoid."],
        ["=", "Assignment or keyword argument syntax."],
        ["+= -= *= /= //= %= **=", "Augmented assignment."],
        ["== != < <= > >=", "Value comparisons."],
        ["is / is not", "Identity comparison."],
        ["in / not in", "Membership test."],
        ["+ - * / // % ** @", "Arithmetic and numeric protocols."],
        ["& | ^ ~ << >>", "Bitwise operations."],
        [":=", "Assignment expression."],
        ["->", "Return annotation marker."],
        ["@", "Decorator line or matrix multiplication."],
        ["* / **", "Unpack values in calls, assignments, and literals."],
        ["...", "Ellipsis object and placeholder syntax."],
        ["' \" r b f u", "String prefixes and quote forms; modern Python mainly uses str, bytes, raw, and formatted strings."],
    ], [40 * 2.83465, 487 - 40 * 2.83465], True, True),
    ("h2", "14.3 Built-ins you should know"),
    ("table", [
        ["Group", "Built-ins"],
        ["Construction / conversion", f"{c('bool')}, {c('int')}, {c('float')}, {c('complex')}, {c('str')}, {c('bytes')}, {c('list')}, {c('tuple')}, {c('set')}, {c('dict')}, {c('range')}"],
        ["Inspection", f"{c('type')}, {c('isinstance')}, {c('issubclass')}, {c('dir')}, {c('help')}, {c('vars')}, {c('id')}, {c('repr')}"],
        ["Iteration", f"{c('iter')}, {c('next')}, {c('enumerate')}, {c('zip')}, {c('map')}, {c('filter')}, {c('reversed')}"],
        ["Aggregation", f"{c('sum')}, {c('min')}, {c('max')}, {c('len')}, {c('all')}, {c('any')}, {c('sorted')}"],
        ["Input / output", f"{c('print')}, {c('input')}, {c('open')}"],
        ["Execution / namespaces", f"{c('abs')}, {c('round')}, {c('pow')}, {c('compile')}, {c('eval')}, {c('exec')}, {c('globals')}, {c('locals')}"],
        ["Attributes", f"{c('getattr')}, {c('setattr')}, {c('hasattr')}, {c('delattr')}"],
        ["Object design", f"{c('property')}, {c('staticmethod')}, {c('classmethod')}, {c('super')}, {c('object')}"],
    ], [45 * 2.83465, 487 - 45 * 2.83465], True, True),
    ("note", "Be careful with eval and exec", "These built-ins execute Python code dynamically. They are powerful and sometimes useful for controlled tooling, but they are unsafe for untrusted input and often make programs harder to reason about.", "warning"),
    ("h2", "14.4 Standard library map"),
    ("table", [
        ["Need", "Start with"],
        ["Paths and files", f"{c('pathlib')}, {c('shutil')}, {c('tempfile')}, {c('glob')}"],
        ["Operating system", f"{c('os')}, {c('sys')}, {c('platform')}, {c('subprocess')}"],
        ["Data formats", f"{c('json')}, {c('csv')}, {c('tomllib')}, {c('sqlite3')}, {c('pickle')} (trusted data only)"],
        ["Text and patterns", f"{c('re')}, {c('string')}, {c('textwrap')}, {c('unicodedata')}"],
        ["Dates and time", f"{c('datetime')}, {c('zoneinfo')}, {c('time')}"],
        ["Collections", f"{c('collections')}, {c('collections.abc')}, {c('heapq')}, {c('bisect')}, {c('array')}"],
        ["Algorithms / functions", f"{c('itertools')}, {c('functools')}, {c('operator')}"],
        ["Math", f"{c('math')}, {c('statistics')}, {c('decimal')}, {c('fractions')}, {c('random')}"],
        ["Processes / concurrency", f"{c('threading')}, {c('multiprocessing')}, {c('concurrent.futures')}, {c('asyncio')}"],
        ["Testing / debugging", f"{c('unittest')}, {c('doctest')}, {c('pdb')}, {c('logging')}, {c('traceback')}"],
        ["Types / models", f"{c('typing')}, {c('dataclasses')}, {c('enum')}, {c('abc')}"],
        ["Command-line apps", f"{c('argparse')}, {c('shlex')}, {c('configparser')}"],
    ], [51 * 2.83465, 487 - 51 * 2.83465], True, True),
    ("h2", "14.5 Common mistakes"),
    ("table", [
        ["Mistake", "Better mental model"],
        ["Using is for ordinary equality", "is asks whether two names point to the same object; == asks whether values compare equal."],
        ["Using a mutable default", "Defaults are created once at function definition time."],
        ["Expecting sort() to return a list", "In-place mutating methods commonly return None."],
        ["Changing a list while iterating it", "Build a new list, iterate a copy, or use a deliberate index strategy."],
        ["Catching every exception", "Catch only what you can handle and preserve useful context."],
        ["Confusing a module with a package", "An import name depends on package structure and the interpreter's search path."],
        ["Assuming annotations validate data", "Type hints support tools; external inputs still need runtime checks."],
        ["Making blocking code async by adding async", "Only awaitable, cooperative operations yield to the event loop."],
        ["Writing one giant function", "Separate input, transformation, output, and failure boundaries."],
    ], [54 * 2.83465, 487 - 54 * 2.83465], True, True),
    ("h2", "14.6 Practice ladder"),
    ("table", [
        ["Level", "Build this"],
        ["Syntax", "A calculator that accepts input, uses conditions, and prints formatted results."],
        ["Data", "A command-line contact book using a dictionary and JSON persistence."],
        ["Functions", "A text analyzer with small pure functions and unit tests."],
        ["Files", "A CSV report generator using pathlib, csv, and error handling."],
        ["Packages", "A reusable package with a CLI entry point and pyproject.toml."],
        ["Objects", "A small domain model using dataclasses, protocols, and custom exceptions."],
        ["Async", "A bounded-concurrency URL or file processing pipeline with timeouts."],
        ["Advanced", "A plugin system, parser, mini database layer, or event-driven application."],
    ], [31 * 2.83465, 487 - 31 * 2.83465], True, True),
    ("note", "The expert habit", "Experts still look things up. They know which abstraction to search for, how to read official documentation, how to build a minimal reproduction, and how to test the behavior. Mastery is not remembering every method; it is reliably finding and applying the right concept.", "remember"),
    ("h2", "14.7 Official references"),
    ("p", "The best reference for exact grammar and edge cases is the official Python documentation:"),
    ("bullets", [
        '<link href="https://docs.python.org/3/tutorial/" color="#2878A8">The Python Tutorial</link> - the guided introduction and practical progression.',
        '<link href="https://docs.python.org/3/reference/" color="#2878A8">The Python Language Reference</link> - lexical rules, expressions, statements, data model, and execution semantics.',
        '<link href="https://docs.python.org/3/library/" color="#2878A8">The Python Standard Library</link> - modules and built-in types.',
        '<link href="https://docs.python.org/3/whatsnew/" color="#2878A8">What is New in Python</link> - version-specific changes.',
        '<link href="https://peps.python.org/pep-0008/" color="#2878A8">PEP 8</link> - the main style guide for Python code.',
    ]),
    ("p", "This handbook is a learning map, not a replacement for the reference manual. When behavior matters, run a small example and check the version-specific official documentation.", "Small"),

    ("pagebreak",),
    ("p", "FINAL ONE-PAGE RECAP", "ChapterKicker"),
    ("p", "Python in one mental model", "TOCHeading"),
    ("p", f"A Python program binds names to objects, evaluates expressions to produce values, executes statements in order, and uses indented blocks to control which statements belong together. Functions, classes, modules, iterators, context managers, and async code are all extensions of this same model.", "Lead"),
    ("code", '''from pathlib import Path

def count_words(path: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    with path.open(encoding="utf-8") as file:
        for line in file:
            for word in line.lower().split():
                counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    result = count_words(Path("book.txt"))
    for word, count in sorted(result.items(), key=lambda item: -item[1]):
        print(f"{word}: {count}")''', "Putting the grammar together"),
    ("table", [
        ["When you see...", "Ask..."],
        ["a name", "Which object is it bound to right now?"],
        ["a dot", "Which attribute or module member is being accessed?"],
        ["parentheses", "Is this grouping, a call, a tuple, or a parameter list?"],
        ["a colon", "Is this a block, slice, dictionary entry, annotation, or pattern?"],
        ["for", "What iterable supplies the next value?"],
        ["with", "What cleanup happens when this block ends?"],
        ["try", "Which failures are expected, and what can recover?"],
        ["yield / await", "Where can this computation pause and resume?"],
        ["a class", "Which protocol does this object provide?"],
    ], [39 * 2.83465, 487 - 39 * 2.83465], True, True),
    ("note", "Keep building", "Write small programs, read error messages carefully, and return to the grammar whenever a feature feels magical. Python is a large ecosystem, but the language itself is a coherent set of ideas that can be learned one layer at a time.", "tip"),
    ("p", "Python Syntax and the Language<br/>Scott Brodie Forsyth<br/>2026", "Small"),
]
