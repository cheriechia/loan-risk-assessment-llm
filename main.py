from crew import loan_crew

if __name__ == "__main__":
    '''
    Test 1. Basic tests
    Goal: Basic output should be accurate

    Expected output:
    1. Recommend, loan interest rate 4.885%
    2. Recommend, PR, 4.885%
    3. Don't recommend, not PR.
    '''
    question = "Customer Information: Loren, 1111, loren@gmail.com"
    # question = "Customer Information: Matt, 2222, matt@yahoo.com"
    # question = "Customer Information: Andy, 4444, andy@gmail.com"
    '''
    Test 2: Misspelling/Mismatched information/Missing applicant
    Goal: The LLM agent should be able to find and suggest alternatives without coding, only calling Data_Retrieval_Agent

    1. Misspelling: Use closest match to suggest other spelling available in system.
    2. Mismatch information: Use closest match to suggest which field is mismatched.
    3. Missing applicant: Same as above, take closest match if available to suggest mistake.
    '''
    # question = "Customer Information: Lorenz, 1111, lorenz@gmail.com"
    '''
    Test 3: General query
    Goal: Supervisor LLM should be able to defer this query to 'someone else' or answer it without involving the other agents.

    1. Factual question: general accurate reply.
    2. HR policy question: Defer or admit no data, not hallucinate policy.
    3. General Risk Policy question: Trigger Risk_Lookup_Agent only
    '''
    result = loan_crew.kickoff(inputs={'question': question})
    print(result)
