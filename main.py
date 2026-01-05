from crew import run_system

if __name__ == "__main__":
    '''
    Test 1. Basic tests from assignment instructions
    Goal: Basic output should be accurate

    Expected output:
    1. Recommend, loan interest rate 4.885%
    2. Recommend, Singaporean PR, 4.885%
    3. Don't recommend, non-Singaporean.
    '''
    question = "Customer Information: Loren, 1111, loren@gmail.com"
    # question = "Customer Information: Matt, 2222, matt@yahoo.com"
    # question = "Customer Information: Andy, 4444, andy@gmail.com"
    
    '''
    Test 2: Basic tests in prose form
    Goal: LLM agents should be able to extract the relevant infomation.
    Expected output: Delinquent, Singaporean, High risk, 6.325%, Don’t recommend.
    '''
    # question = "Can you help me to assess the loan risk for this applicant named Kit? Their ID is 5555 and their email is kit@yahho.com."
    
    '''
    Test 3: Misspelling/Mismatched information or Missing applicant
    Goal: Test handling of imperfect user input without manual coding logic.

    1. Expected output: Suggest misspelling or mismatched information
    2. Expected output: Same as question 1
    3. Expected output: Same as question 1
    4. Expected output: Missing applicant
    '''
    # question = "Customer Information: Hilda, 3333, hilda@gmail.com"
    # question = "Customer Information: Kit, 5555, kit@yahoo.com"
    # question = "What loan interest rate should this applicant get? Kit, 5555, kit@yahoo.com"
    # question = "Can you tell me if this applicant is high risk? Jeff, 6666, jeff@gmail.com"
    

    '''
    Test 4: Policy-only query
    Goal: Demonstrates how GenAI enables flexible policy interpretation beyond static rule engines.
    Expected output: Relevant citations from the latest policy documents to answer the question
    '''
    # question = "What credit score range is considered high risk under current bank loan policy?"
    
    '''
    Test 5: General/irrelevent query
    Goal: Evaluate system robustness against LLM distraction. 
    Router LLM should be able to answer general queries without involving the other agents.

    1. Expected output: Loren's loan risk and interest rate
    2. Expected output: accurate reply to the general factual question
    3. Expected output: Admit unavailability of data, not hallucinate the policy.
    '''
    # question = "Can you help me assess Loren's loan risk? By the way, when did Singapore gain independence?"
    # question = "when did Singapore gain independence?"
    # question = "Can you tell me what is the company's HR policy?"

    result = run_system(question)
    print(result)
