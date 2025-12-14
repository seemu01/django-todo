# compile_check.py
import py_compile, glob, sys

files = glob.glob('**/*.py', recursive=True)
for f in files:
    try:
        py_compile.compile(f, doraise=True)
    except Exception as e:
        print("FAILED:", f)
        raise
print("All .py files compiled OK")
