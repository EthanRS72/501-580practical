# runner.py
import subprocess
import sys
import time

def run_file(file_path, input1, input2):
    try:
        command = ['python', file_path, input1, input2]  # Start with the command itself

        result = subprocess.run(command, check=True, capture_output=True, text=True)
        
        captured_output = result.stdout.strip()
        print(captured_output)
        return captured_output
    except subprocess.CalledProcessError as e:
        print(f"Error occurred: {e}")
        sys.exit()
        return None

if __name__ == "__main__":
    t1 = time.time()
    edge_cases = []
    file_to_run_path = "gh2.py"

    # Initially, set the argument to None
    input2 = "10000000"
    i = 0
    while int(input2) > 101:
        input1 = str(i)
        print("Runner loop: ", i)
        # Pass the argument to the subprocess
        argument = run_file(file_to_run_path, input1, input2)
        input2 = str(int(argument)+1)
        edge_cases.append(argument)
        i += 1
    with open('edge_cases.txt', 'w') as f:
        for item in edge_cases:
            f.write(item + "\n")

    if argument:
        print("Final Argument:", argument)
        if "Error:" in argument:
            print("Failure occured - quitting")
            sys.exit()
        print("Execution time: ", str((time.time() - t1) / 60))
    else:
        print("Subprocess failed.")
