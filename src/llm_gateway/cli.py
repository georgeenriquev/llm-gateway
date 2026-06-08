"""CLI interface for llm-gateway."""

import sys
import argparse

from llm_gateway import LLMGateway


def main():
    """Entry point for the llm-gateway CLI."""
    parser = argparse.ArgumentParser(
        description="Unified LLM Gateway - Call any model from any provider"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # call command
    call_parser = subparsers.add_parser("call", help="Send a prompt to an LLM model")
    call_parser.add_argument("model", help="Model name (e.g. gpt-4, claude-sonnet-4-2025-01-01, ollama/llama3)")
    call_parser.add_argument("prompt", help="Prompt text to send")
    call_parser.add_argument("--system", "-s", help="System prompt")
    call_parser.add_argument("--temperature", "-t", type=float, default=0.7, help="Temperature (0.0-2.0)")
    call_parser.add_argument("--max-tokens", "-m", type=int, help="Maximum tokens in response")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    gw = LLMGateway()

    if args.command == "call":
        response = gw.call(
            model=args.model,
            prompt=args.prompt,
            system_prompt=args.system,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )

        print(response.text)
        print()
        print("---")
        print(f"Model: {response.model}")
        print(f"Provider: {response.provider}")
        print(f"Tokens: {response.tokens}")
        print(f"Duration: {response.duration_ms:.0f}ms")
        if response.cost_estimate and response.cost_estimate["total"] > 0:
            cost = response.cost_estimate
            print(f"Cost: {cost['total']:.6f} {cost['currency']}")


if __name__ == "__main__":
    main()
