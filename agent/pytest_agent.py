"""
agent/pytest_agent.py
Main pytest generation agent using LangChain ReAct + Azure OpenAI.

Usage:
    python agent/pytest_agent.py examples/math_utils.py
    python agent/pytest_agent.py examples/math_utils.py --output generated_tests/
    python agent/pytest_agent.py examples/math_utils.py --verbose
"""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI

load_dotenv()

# Add project root to path for relative imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from agent.tools import ALL_TOOLS
from agent.prompts import SYSTEM_PROMPT, TEST_GENERATION_TEMPLATE


# ──────────────────────────────────────────────
# ReAct prompt template
# ──────────────────────────────────────────────

REACT_PROMPT_TEMPLATE = """You are a pytest expert agent. Use the available tools to generate 
comprehensive unit tests for a Python file.

{system_prompt}

You have access to these tools:
{tools}

Use this format EXACTLY:

Question: the input question or task
Thought: think about what you need to do next
Action: the tool name (must be one of: {tool_names})
Action Input: the input to the tool
Observation: the result of the tool call
... (repeat Thought/Action/Action Input/Observation as needed)
Thought: I now have everything I need
Final Answer: [the complete pytest test code OR "SAVED: path/to/test_file.py"]

Begin!

Question: {input}
Thought: {agent_scratchpad}"""


# ──────────────────────────────────────────────
# PytestAgent class
# ──────────────────────────────────────────────

class PytestAgent:
    """
    LangChain ReAct agent that generates pytest unit tests from Python source files.

    Architecture:
        Source file → ReAct Agent → Azure OpenAI GPT-4 → test_<name>.py
        Tools: read_python_file, extract_function_signatures,
               write_test_file, validate_python_syntax, dry_run_pytest
    """

    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.llm = self._build_llm()
        self.executor = self._build_executor()

    def _build_llm(self) -> AzureChatOpenAI:
        """Initialise Azure OpenAI client via LangChain."""
        endpoint  = os.getenv("AZURE_OPENAI_ENDPOINT", "")
        api_key   = os.getenv("AZURE_OPENAI_API_KEY", "")
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

        if not endpoint or not api_key:
            raise EnvironmentError(
                "AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY must be set in .env"
            )

        return AzureChatOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            azure_deployment=deployment,
            api_version=api_version,
            temperature=0,          # Deterministic code generation
            max_tokens=4096,
        )

    def _build_executor(self) -> AgentExecutor:
        """Build the ReAct agent executor with all tools."""
        prompt = PromptTemplate.from_template(
            REACT_PROMPT_TEMPLATE,
            partial_variables={"system_prompt": SYSTEM_PROMPT},
        )
        agent = create_react_agent(
            llm=self.llm,
            tools=ALL_TOOLS,
            prompt=prompt,
        )
        return AgentExecutor(
            agent=agent,
            tools=ALL_TOOLS,
            verbose=self.verbose,
            max_iterations=10,
            handle_parsing_errors=True,
            return_intermediate_steps=self.verbose,
        )

    # ──────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────

    def generate_tests(
        self,
        source_path: str,
        output_dir: str | None = None,
    ) -> str:
        """
        Generate pytest tests for a Python source file.

        Args:
            source_path: Path to the .py file to test.
            output_dir: Directory where test file will be saved.
                        Defaults to generated_tests/ next to the source.

        Returns:
            Path to the generated test file.
        """
        src = Path(source_path).resolve()
        if not src.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")

        # Determine output path
        if output_dir:
            out_dir = Path(output_dir)
        else:
            out_dir = src.parent.parent / "generated_tests"

        out_dir.mkdir(parents=True, exist_ok=True)
        test_filename = f"test_{src.stem}.py"
        test_path = out_dir / test_filename

        # Determine module import path (relative to project root)
        project_root = src.parent.parent
        module_path = src.relative_to(project_root).with_suffix("")
        module_dotted = str(module_path).replace("/", ".").replace("\\", ".")

        # Build the agent task
        task = (
            f"Generate complete pytest tests for the Python file at: {src}\n"
            f"Steps:\n"
            f"1. Use read_python_file to read: {src}\n"
            f"2. Use extract_function_signatures to understand the code structure\n"
            f"3. Generate comprehensive pytest tests covering: happy paths, edge cases, exceptions\n"
            f"4. Use validate_python_syntax to verify the generated test code\n"
            f"5. Use write_test_file to save tests to: {test_path}\n"
            f"6. Use dry_run_pytest to verify pytest can collect the tests\n"
            f"The module to import from is: {module_dotted}\n"
            f"The first line of the test file MUST be: import pytest"
        )

        print(f"\n🤖 Pytest Agent — generating tests for: {src.name}")
        print(f"   Output: {test_path}")
        print(f"   LLM: {os.getenv('AZURE_OPENAI_DEPLOYMENT', 'gpt-4o')}\n")

        result = self.executor.invoke({"input": task})
        output = result.get("output", "")

        print(f"\n✅ Agent finished.")
        print(f"   {output}")

        if test_path.exists():
            print(f"\n   Run tests with: pytest {test_path} -v\n")
            return str(test_path)

        return output


# ──────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Generate pytest unit tests from a Python source file using LangChain + Azure OpenAI"
    )
    parser.add_argument("source", help="Path to the Python source file")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output directory for the test file (default: generated_tests/)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show agent reasoning steps"
    )
    args = parser.parse_args()

    try:
        agent = PytestAgent(verbose=args.verbose)
        agent.generate_tests(args.source, output_dir=args.output)
    except EnvironmentError as e:
        print(f"\n⚠️  Configuration error: {e}")
        print("   Copy .env.example to .env and fill in your Azure credentials.")
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"\n❌ {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
