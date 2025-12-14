from crew import loan_crew

if __name__ == "__main__":
    # question = "Customer Information: Loren, 1111, loren@gmail.com"
    # question = "Customer Information: Matt, 2222, matt@yahoo.com"
    question = "Customer Information: Andy, 4444, andy@gmail.com"
    result = loan_crew.kickoff(inputs={'question': question})
    print(result)
