"""Send the test question to the LLM WITHOUT any document (baseline)."""
import argparse, os, datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="openai/gpt-oss-120b")
    p.add_argument("--question-file", default="../../docs/mission.md")
    p.add_argument("--out", default="../../docs/llm_seul_reponse.md")
    args = p.parse_args()

    question = open(args.question_file, encoding="utf-8").read()
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    resp = client.chat.completions.create(
        model=args.model,
        messages=[{"role": "user", "content": question}],
        temperature=0,
    )
    answer = resp.choices[0].message.content

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(f"# Réponse LLM seul\n- Modèle : {args.model}\n"
                f"- Date : {datetime.datetime.now():%Y-%m-%d %H:%M}\n"
                f"- Documents fournis : AUCUN\n\n## Question\n{question}\n\n"
                f"## Réponse\n{answer}\n")
    print(answer)

if __name__ == "__main__":
    main()