from app.llm import ask_llm


def pro_agent(question: str) -> str:
    prompt = f"""
        You are the Pro Agent in a debate.

        Your job:
        - Argue in favor of the proposal
        - Give practical benefits
        - Mention when this option is a good choice
        - Keep it clear and structured

        Question:
        {question}
        """
    return ask_llm(prompt)


def con_agent(question: str) -> str:
    prompt = f"""
        You are the Con Agent in a debate.

        Your job:
        - Argue against the proposal
        - Explain risks and tradeoffs
        - Mention failure cases
        - Keep it clear and structured

        Question:
        {question}
        """
    return ask_llm(prompt)


def judge_agent(question: str, pro_argument: str, con_argument: str) -> str:
    prompt = f"""
        You are the Judge Agent.

        Question:
        {question}

        Pro Agent argument:
        {pro_argument}

        Con Agent argument:
        {con_argument}

        Your job:
        - Compare both sides
        - Give a balanced final recommendation
        - Mention tradeoffs
        - Give confidence level: Low / Medium / High
        """
    return ask_llm(prompt)

def pro_rebuttal_agent(question: str, con_argument: str) -> str:
    prompt = f"""
        You are the Pro Agent in Round 2 of a debate.

        Question:
        {question}

        Con Agent argument:
        {con_argument}

        Your job:
        - Respond directly to the Con Agent's strongest points
        - Defend the proposal
        - Keep it concise and structured
        """
    return ask_llm(prompt)


def con_rebuttal_agent(question: str, pro_argument: str) -> str:
    prompt = f"""
        You are the Con Agent in Round 2 of a debate.

        Question:
        {question}

        Pro Agent argument:
        {pro_argument}

        Your job:
        - Respond directly to the Pro Agent's strongest points
        - Challenge weak assumptions
        - Keep it concise and structured
        """
    return ask_llm(prompt)