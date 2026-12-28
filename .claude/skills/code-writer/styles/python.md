- Always (or try as much as possible) put imports as
"import XXX, YYY, ZZZ, ...." or "import XXX as AAA" if the name is too long
in this structure
"""
#EXT
[Put external, "pip librairies" here]

#INT
[Put project module/libs here]

#STD
[Put python standard libs here]
"""

- Type every variable, parameter
- Always use "if __name__ == "__main__": ..." if needed
- Put all generic/non-domain/reusable code into helper file
- Put a for-loop only if u need do action at least 3 times
- Instead of "... or ..." use "... if ... else ..."
- Put it as GLOBAL_VARIABLE (not raw/magic values) if it's too long or reused at least 2 times (when u put it be sure that the variable will/might possible evolve at the same time) 