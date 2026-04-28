"""
main.py — Entry point for the LangGraph Resume Agent
Usage: python main.py [--resume path] [--jd path]
"""

import argparse
import sys
from pathlib import Path

# ── path fix so imports work from project root ──
sys.path.insert(0, str(Path(__file__).parent))

from agents.resume_agent import run_resume_agent
from utils.helpers import save_outputs, print_summary


def load_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        print(f"❌  File not found: {path}")
        sys.exit(1)
    return p.read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="LangGraph Resume Analyzer & Generator")
    parser.add_argument(
        "--resume",
        default="data/sample_resumes/sample_resume.txt",
        help="Path to resume (.txt)",
    )
    parser.add_argument(
        "--jd",
        default="data/sample_resumes/sample_job_description.txt",
        help="Path to job description (.txt)",
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save outputs to /outputs folder",
    )
    args = parser.parse_args()

    # Load inputs
    resume_text = load_file(args.resume)
    jd_text     = load_file(args.jd)

    print(f"📄  Resume loaded   : {args.resume}")
    print(f"💼  Job desc loaded : {args.jd}")

    # Run the agent graph
    final_state = run_resume_agent(resume_text, jd_text)

    # Print summary
    print_summary(final_state)

    # Optionally save
    if args.save:
        saved = save_outputs(final_state)
        print("\n💾  Outputs saved:")
        for key, path in saved.items():
            print(f"    {key}: {path}")


if __name__ == "__main__":
    main()
