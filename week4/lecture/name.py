import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments provided.")
for arg in sys.argv[:-1]:
    print("Hello, my name is", arg )

# You can also use "Khang Nam" as the argument to see the output.