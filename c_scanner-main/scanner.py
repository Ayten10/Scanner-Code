import re

# ===== Token Classes =====
KEYWORDS = {
    "int","float","double","char","return","if","else","while","for","main"
}

OPERATORS = {
    "+","-","*","/","=","==","!=","<=",">=","<",">"
}

SEPARATORS = {
    "(",")","{","}",";",","
}

# ===== Regex Pattern =====
token_pattern = re.compile(
    r"""
    //.*                    |   # single-line comment
    /\*[\s\S]*?\*/          |   # block comment
    ==|!=|<=|>=             |   # logical operators
    [+\-*/=]                |   # math operators
    [a-zA-Z_]\w*            |   # identifiers / keywords
    \d+\.\d+                |   # float numbers
    \d+                     |   # integers
    [{}();,]                    # separators
    """,
    re.VERBOSE
)

print("=== Scanner Output ===")

with open("test.cpp", "r") as file:
    code = file.read()

for match in token_pattern.finditer(code):
    tok = match.group()
    start_pos = match.start()

    # ===== Line number only =====
    line_no = code.count("\n", 0, start_pos) + 1

    # ===== Classify token =====
    if tok.startswith("//") or tok.startswith("/*"):
        continue   # skip comments completely

    elif tok in KEYWORDS:
        category = "KEYWORD"

    elif tok in OPERATORS:
        category = "OPERATOR"

    elif tok in SEPARATORS:
        category = "SPECIAL CHARACTER"

    elif re.match(r"^\d+\.\d+$", tok):
        category = "FLOAT"

    elif tok.isdigit():
        category = "INTEGER"

    elif re.match(r"^[a-zA-Z_]\w*$", tok):
        category = "IDENTIFIER"

    else:
        category = "UNKNOWN"

    print(f"<{category}, {tok}>")
