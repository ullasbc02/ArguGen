from app.agents import (
    pro_agent,
    con_agent,
    pro_rebuttal_agent,
    con_rebuttal_agent,
    judge_agent,
)


def run_debate(question: str) -> dict:
    print("\nRunning Pro Agent...")
    pro = pro_agent(question)

    print("\nRunning Con Agent...")
    con = con_agent(question)

    print("\nRunning Pro Rebuttal...")
    pro_rebuttal = pro_rebuttal_agent(question, con)

    print("\nRunning Con Rebuttal...")
    con_rebuttal = con_rebuttal_agent(question, pro)

    print("\nRunning Judge Agent...")
    final = judge_agent(
        question,
        pro + "\n\nPro Rebuttal:\n" + pro_rebuttal,
        con + "\n\nCon Rebuttal:\n" + con_rebuttal,
    )

    return {
        "question": question,
        "pro": pro,
        "con": con,
        "pro_rebuttal": pro_rebuttal,
        "con_rebuttal": con_rebuttal,
        "final": final,
    }