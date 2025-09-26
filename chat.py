from LLM import ask_mistral_with_context
import textwrap
import time

def main():
    print("ask local AI, type 'exit' to quit")
    while True:
        user_input = input("you: ")
        if user_input.lower() == "exit":
            break

        start_time = time.time()
        answer = ask_mistral_with_context(user_input)
        end_time = time.time()

        runtime = end_time - start_time
        print("")
        print(textwrap.fill(answer, width=100, initial_indent='- ', subsequent_indent=' '))
        print(runtime)
if __name__ == "__main__":
    main()