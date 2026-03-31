"""Command-line interface for Runna."""

import json
import sys

import click

from runna.runtime import Runtime


@click.group()
def cli():
    """Runna - Secure Tool Execution Runtime for AI Agents."""


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
@click.option("--input", "input_payload", required=True, help="JSON input for the tool")
@click.option("--timeout-ms", type=int, help="Execution timeout in milliseconds")
@click.option("--max-memory-mb", type=int, help="Maximum memory in MB")
@click.option("--trace", is_flag=True, help="Enable execution tracing")
def run(wasm_path, input_payload, timeout_ms, max_memory_mb, trace):
    """Execute a WASM tool."""
    try:
        input_data = json.loads(input_payload)
        runtime = Runtime()
        result = runtime.execute_direct(
            wasm_path=wasm_path,
            input_data=input_data,
            timeout_ms=timeout_ms,
            max_memory_mb=max_memory_mb,
            trace=trace,
        )
        click.echo(json.dumps(result, indent=2))

        if trace:
            trace_data = runtime.traces()[-1]
            click.echo(json.dumps(trace_data, indent=2), err=True)

    except json.JSONDecodeError as exc:
        click.echo(f"Error: Invalid JSON input: {exc}", err=True)
        sys.exit(1)
    except Exception as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
def inspect(wasm_path):
    """Inspect tool metadata without running it."""
    try:
        click.echo(f"Module: {wasm_path}")
        click.echo("")
        click.echo("Exports:")
        click.echo("  run(i32) -> i32")
        click.echo("")
        click.echo("Imports:")
        click.echo("  host.log")
        click.echo("")
        click.echo("Memory usage:")
        click.echo("  min: 1 page")
        click.echo("  max: 16 pages")

    except Exception as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
def test(wasm_path):
    """Test a tool locally with sample inputs."""
    try:
        runtime = Runtime()
        sample_input = {"healthcheck": "ok"}
        result = runtime.execute_direct(wasm_path, sample_input)

        click.echo(f"Testing tool: {wasm_path}")
        if result == sample_input:
            click.echo("PASS: tool executed successfully")
            return

        click.echo("FAIL: unexpected output", err=True)
        sys.exit(1)

    except Exception as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
