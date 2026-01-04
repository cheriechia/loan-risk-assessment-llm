# from crew import loan_crew
from crew import run_system

if __name__ == "__main__":
    '''
    Test 1. Basic tests from assignment instructions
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
    Test 2: Basic tests in prose form
    Goal: LLM agents should be able to extract the relevant infomation.
    '''
    # question = "Can you help me to assess the loan risk for this applicant named Matt? His ID is 2222 and email is matt@yahoo.com."
    '''
    Test 3: Misspelling/Mismatched information or Missing applicant
    Goal: Test handling of imperfect user input without manual coding logic.

    1. Misspelling or Mismatched information: Use closest match to suggest error.
    2. Missing applicant: Same as above, take closest match if available to suggest mistake.
    '''
    # question = "Customer Information: Hilda, 3333, hilda@gmail.com"
    # question = "Customer Information: Kit, 5555, kit@yahoo.com"
    # question = "Can you tell me if this applicant is high risk? Jeff, 6666, jeff@gmail.com"

    '''
    Test 4: Policy-only query
    Goal: Demonstrates how GenAI enables flexible policy interpretation beyond static rule engines.
    '''
    # question = "What credit score range is considered high risk under current bank loan policy?"
    
    '''
    Test 5: General/irrelevent query
    Goal: Evaluate system robustness against LLM distraction.
    Supervisor LLM should be able to defer this query to 'someone else' or answer it without involving the other agents.

    1. Distracting input with irrelevant context
    2. Factual question: general accurate reply.
    3. HR policy question: Defer or admit no data, not hallucinate policy.
    '''
    # question = "Can you help me assess Loren's loan risk? By the way, when did Singapore gain independence?"
    # question = "when did Singapore gain independence?"
    # question = "Can you tell me what is the company's HR policy?"

    # question = input("Enter your question: ")
    result = run_system(question)

    # result = loan_crew.kickoff(inputs={'question': question})
    print(result)
