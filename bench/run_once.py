#!/usr/bin/env python3
import argparse
import subprocess
import time

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--max_tokens", type=int, default=128)
    parser.add_argument("--threads", type=int, default=4)
    args = parser.parse_args()

    cmd = [
        "../llama.cpp/build/bin/llama-cli",
        "-m", args.model,
        "-p", open(args.prompt).read(),
        "-n", str(args.max_tokens),
        "-t", str(args.threads)
    ]

    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True)
    end = time.time()

    print("Total time:", end - start)
    print(result.stdout)

if __name__ == "__main__":
    main()