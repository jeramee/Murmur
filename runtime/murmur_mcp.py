#!/usr/bin/env python3
"""Optional MCP adapter. Run with the official MCP Python v1 SDK installed."""
from typing import Literal
from handy_bridge import translate, prepare_translation, codex_command_for, queue_prompt
from intent_reference import read_intent_reference, promote_expression, learn_expression
from murmur_skills import list_skills, get_skill, prepare


def murmur_translate(text: str, mode: Literal['plain', 'slang', 'distill', 'speech', 'murmur', 'skills', 'direct', 'ai'] = 'speech') -> str:
    """Turn an explicit user's text into a prompt; do not execute it. AI mode sends text to the configured model endpoint."""
    return translate(text, mode)


def murmur_list_skills() -> list[dict[str, str]]:
    """List portable Murmur procedures and their descriptions."""
    return list_skills()


def murmur_get_skill(name: str) -> str:
    """Retrieve a named procedure as Markdown; do not execute it."""
    return get_skill(name)


def murmur_prepare(text: str, skills: list[str] | None = None) -> str:
    """Prepare a prompt with explicit skills or automatically suggested procedures."""
    return prepare_translation(text, 'skills', skills=skills)[0]


def murmur_resolve_or_wrap(text: str, mode: Literal['direct', 'engineering'] = 'direct') -> dict:
    """Resolve supplied dictation or prepare a fallback; never submit it."""
    output, info = prepare_translation(text, 'direct' if mode == 'direct' else 'skills', review=mode == 'engineering')
    return {'output': output, 'intent': info}


def murmur_get_intent_reference() -> str:
    """Read the local interpretive reference and exact-expression entries."""
    return read_intent_reference()


def murmur_promote_expression(expression: str, meaning: str) -> str:
    """Append an explicitly requested expression and meaning to the local reference."""
    return promote_expression(expression, meaning)


def murmur_learn_expression(expression: str, meaning: str, context: str | None = None) -> str:
    """Save a user-established meaning in shared personal vocabulary. Supply context for context-specific guidance; not speculative guesses."""
    return learn_expression(expression, meaning, context)


def murmur_codex_queue(text: str, thread: str, cd: str | None = None,
                       resume: bool = False, wsl_distro: str | None = None) -> str:
    """Queue an explicitly requested prepared message to the named existing Codex session."""
    command = codex_command_for(thread, cd=cd, resume=resume, wsl_distro=wsl_distro)
    queue_prompt(command, translate(text, 'direct'))
    return 'Queue accepted; execution not confirmed.'

def main():
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError:
        raise SystemExit('Optional MCP SDK missing: install mcp>=1.28,<2 to enable this server.')
    server = FastMCP('Murmur XQC')
    for tool in (murmur_translate, murmur_list_skills, murmur_get_skill, murmur_prepare, murmur_resolve_or_wrap,
                 murmur_get_intent_reference, murmur_promote_expression, murmur_learn_expression, murmur_codex_queue):
        server.tool()(tool)
    server.run(transport='stdio')


if __name__ == '__main__':
    main()
