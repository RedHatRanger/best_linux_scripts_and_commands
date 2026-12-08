#!/usr/bin/env python3

import argparse

def create_greeting(name: str, time_of_day: str) -> str:
    return f"Good {time_of_day}, {name}! Ready to automate."

def main():
    # 1. Create the parser object
    parser = argparse.ArgumentParser(description="A friendly CLI greeting tool.")
    
    # 2. Add arguments
    parser.add_argument("--name", type=str, default="Developer",
                        help="The name of the person to greet.")
    parser.add_argument("--time", type=str, default="morning",
                        help="The time of day (morning, afternoon, evening).")
    
    # 3. Parse arguments
    args = parser.parse_args()

    # 4. Print ASCII art safely
    print(r"""
        _nnnn_
       dGGGGMMb     ,"".
      @p~qp~~qMb    | Linux
      M|@||@) M|   /   Rules
      @,----.JM|  '
     JS^\__/  qKL
    dZP        qKRb
   dZP          qKKb
  fZP            SMMb
  HZM            MMMM
  FqM            MMMM
__| ".        |\dS"qML
|    `.       | `' \Zq
_)      \.___.,|     .'
\____   )MMMMMM|   .'
      `-' hjm
""")

    # 5. Use parsed arguments
    message = create_greeting(args.name, args.time)
    print(message)
    print("Let's get started!")

if __name__ == "__main__":
    main()
