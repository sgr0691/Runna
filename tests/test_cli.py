"""Tests for the Runna CLI."""

import os
import tempfile

from click.testing import CliRunner

from runna.cli import cli


def _temp_wasm_path() -> str:
    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as handle:
        handle.write(b"\x00\x61\x73\x6d")
        return handle.name


def test_cli_run_executes_tool_and_prints_result():
    wasm_path = _temp_wasm_path()
    runner = CliRunner()

    try:
        result = runner.invoke(
            cli,
            ["run", wasm_path, "--input", '{"text":"hello"}'],
        )
        assert result.exit_code == 0
        assert '"text": "hello"' in result.output
    finally:
        os.unlink(wasm_path)


def test_cli_run_with_trace_prints_trace_to_stderr():
    wasm_path = _temp_wasm_path()
    runner = CliRunner()

    try:
        result = runner.invoke(
            cli,
            ["run", wasm_path, "--input", '{"text":"hello"}', "--trace"],
        )
        assert result.exit_code == 0
        assert '"tool_name": "__direct__"' in result.output
    finally:
        os.unlink(wasm_path)


def test_cli_inspect_displays_expected_sections():
    wasm_path = _temp_wasm_path()
    runner = CliRunner()

    try:
        result = runner.invoke(cli, ["inspect", wasm_path])
        assert result.exit_code == 0
        assert "Exports:" in result.output
        assert "Imports:" in result.output
        assert "Memory usage:" in result.output
    finally:
        os.unlink(wasm_path)


def test_cli_test_command_passes_for_valid_tool():
    wasm_path = _temp_wasm_path()
    runner = CliRunner()

    try:
        result = runner.invoke(cli, ["test", wasm_path])
        assert result.exit_code == 0
        assert "PASS" in result.output
    finally:
        os.unlink(wasm_path)
