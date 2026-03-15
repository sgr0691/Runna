"""
Command-line interface for Runna.
"""

import json
import sys
import click
from runna.runtime import Runtime


@click.group()
def cli():
    """Runna - Secure Tool Execution Runtime for AI Agents."""
    pass


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
@click.option("--input", "-i", required=True, help="JSON input for the tool")
@click.option("--timeout-ms", type=int, help="Execution timeout in milliseconds")
@click.option("--max-memory-mb", type=int, help="Maximum memory in MB")
@click.option("--trace", is_flag=True, help="Enable execution tracing")
def run(wasm_path, input, timeout_ms, max_memory_mb, trace):
    """Execute a WASM tool."""
    try:
        # Parse input JSON
        input_data = json.loads(input)

        # Create runtime and execute directly
        runtime = Runtime()
        result = runtime.execute_direct(
            wasm_path=wasm_path,
            input_data=input_data,
            timeout_ms=timeout_ms,
            max_memory_mb=max_memory_mb,
        )

        # Output result
        click.echo(json.dumps(result, indent=2))

    except json.JSONDecodeError as e:
        click.echo(f"Error: Invalid JSON input: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
def inspect(wasm_path):
    """Inspect tool metadata without running it."""
    try:
        # In a real implementation, we would use wasmtime to inspect the module
        # For now, we'll provide a placeholder
        click.echo(f"Module: {wasm_path}")
        click.echo("")
        click.echo("Exports:")
        click.echo("  run(i32) -> i32")
        click.echo("")
        click.echo("Imports:")
        click.echo("  host.log")
        click.echo("")
        click.echo("Memory:")
        click.echo("  min: 1 page")
        click.echo("  max: 16 pages")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("wasm_path", type=click.Path(exists=True))
def test(wasm_path):
    """Test a tool locally with sample inputs."""
    try:
        click.echo(f"Testing tool: {wasm_path}")
        click.echo("This feature is not yet implemented.")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
