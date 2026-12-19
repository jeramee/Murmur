#!/usr/bin/env python3
"""Use existing Murmur text translation as a local Handy post-processor."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from xqc import convert, semantic_translate
from intent_reference import resolve, ROOT
from voice_commands import VoiceCommandSettings
from untranslatable import (assess_translatability, format_untranslatable_prompt, DEFAULT_REFERENCE_PATHS,
                            maybe_wrap_untranslatable as apply_untranslatable_fallback)

MODES = ('plain', 'speech', 'distill', 'slang', 'murmur', 'skills', 'direct', 'ai')
MODEL_IDS = tuple(f'murmur-{mode}' for mode in MODES if mode != 'ai')
TEXT_BOUNDARIES = {
    'paragraph_break': '\n\n',
    'new_prompt_section': '\n\n---\n\n',
}
REVIEW_DIR = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1])) / 'runtime' / 'review'
REVIEW_FILES = {
    '/': ('index.html', 'text/html; charset=utf-8'),
    '/review': ('index.html', 'text/html; charset=utf-8'),
    '/review/': ('index.html', 'text/html; charset=utf-8'),
    '/review/style.css': ('style.css', 'text/css; charset=utf-8'),
    '/review/app.js': ('app.js', 'text/javascript; charset=utf-8'),
}


def prepare_translation(text: str, mode: str = 'speech', *, resolution=None, skills=None, review=False):
    """One translation path for review, focused paste, MCP and Codex delivery."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError('Provide nonempty transcript text')
    if mode == 'plain':
        return text, None
    if mode == 'ai':
        return semantic_translate(text, endpoint=os.environ.get('MURMUR_AI_ENDPOINT', ''),
                                  model=os.environ.get('MURMUR_AI_MODEL', ''),
                                  api_key=os.environ.get('MURMUR_AI_API_KEY')), None
    resolved, info = resolution if resolution is not None else resolve(text)
    effective = resolved if info['status'] == 'reference' else text
    if mode == 'skills':
        from murmur_skills import prepare
        output = prepare(effective, skills)
    else:
        output = convert(effective, mode)
    # Structured workflow specifications are not speech to be reinterpreted.
    if mode == 'murmur':
        return output, None
    if info['status'] == 'reference':
        return output, info
    # Assess compact local interpretation, not the Markdown scaffolding.
    assessment = assess_translatability(text, resolved,
        force_untranslatable=info['detail'].startswith(('Conflicting reference meanings', 'Context-specific personal vocabulary')))
    if info['detail'].startswith('Context-specific personal vocabulary'):
        assessment.reasons = [info['detail']]
    # Engineering review is explicitly a prepare-for-agent workflow. A lookup
    # miss delegates interpretation even if no specific noise/slang cue matched.
    lookup_miss = review and info['status'] == 'unresolved' and not assessment.is_untranslatable
    if lookup_miss:
        assessment = assess_translatability(text, resolved, force_untranslatable=True)
        assessment.reasons = ['Local lookup did not resolve the expression; consult the reference and conversational context.']
    if assessment.is_untranslatable:
        # Preserve selected skills / hints too, without mistaking them for resolution.
        refs = [*DEFAULT_REFERENCE_PATHS, 'references/intent_reference.md',
                str(ROOT / 'docs' / 'murmur-intent-reference.md'),
                str(ROOT / 'references' / 'intent_reference.md'),
                'references/user_vocabulary.md', str(ROOT / 'references/user_vocabulary.md'),
                'skills/murmur-learn/SKILL.md', str(ROOT / 'skills/murmur-learn/SKILL.md')]
        if os.name == 'nt' and ROOT.drive:
            wsl_root = '/mnt/' + ROOT.drive[0].lower() + '/' + '/'.join(ROOT.parts[1:])
            refs.extend([wsl_root + '/docs/murmur-intent-reference.md',
                         wsl_root + '/references/intent_reference.md',
                         wsl_root + '/references/user_vocabulary.md',
                         wsl_root + '/skills/murmur-learn/SKILL.md'])
        wrapped = format_untranslatable_prompt(text, resolved, assessment=assessment,
                                              reference_paths=refs,
                                              context_note=('A local lookup miss does not establish that the wording is nonsense. '
                                                            'Retain ordinary language and identifiers; consult the reference '
                                                            'before attempting to interpret uncertain expressions.')
                                              if lookup_miss else None)
        if mode != 'direct' and output != resolved:
            wrapped += '\n## Locally prepared draft (may contain unresolved wording)\n\n' + output
        from murmur_skills import get_skill
        wrapped += '\n\n## Personal vocabulary learning\n\n' + get_skill('murmur-learn').split('---', 2)[2].strip() + '\n'
        return wrapped, {'status': assessment.status, 'detail': '; '.join(assessment.reasons)}
    return output, info


def translate(text: str, mode: str = 'speech', *, resolution=None) -> str:
    return prepare_translation(text, mode, resolution=resolution)[0]


def codex_command_for(thread, *, executable=None, wsl_distro=None, cd=None, resume=False):
    if not thread or not thread.strip():
        raise ValueError('Specify an existing Codex session UUID or exact name')
    prefix = ['wsl.exe', '-d', wsl_distro, '--'] if wsl_distro else []
    executable = executable or ('codex.exe' if os.name == 'nt' and not prefix else 'codex')
    command = [*prefix, executable, 'queue', '--thread', thread]
    if cd:
        command += ['--cd', cd]
    if resume:
        command.append('--resume')
    return command


def queue_prompt(command, output):
    subprocess.run([*command, '--message', output], check=True, timeout=30, capture_output=True)
    print('Codex CLI accepted queue request; instruction execution is not confirmed.', flush=True, file=sys.stderr)
    return {'status': 'accepted', 'target': 'Codex CLI queue', 'execution_confirmed': False}


def complete(payload: dict, codex_command=None, *, bypass=False, voice_commands=None) -> dict:
    """Accept Handy's unstructured Chat Completions request with raw user text."""
    if not isinstance(payload, dict):
        raise ValueError('Expected a JSON object')
    model = payload.get('model')
    if model not in MODEL_IDS and not (model == 'murmur-codex' and codex_command):
        raise ValueError('Select a listed Murmur model')
    if payload.get('stream') or payload.get('response_format', {}).get('type', 'text') != 'text':
        raise ValueError('Use non-streaming plain text output')
    messages = payload.get('messages')
    if not isinstance(messages, list):
        raise ValueError('Expected a messages list')
    users = [m.get('content') for m in messages if isinstance(m, dict) and m.get('role') == 'user']
    if len(users) != 1:
        raise ValueError('Expected one raw transcript in the user message')
    mode = 'direct' if model == 'murmur-codex' else model.removeprefix('murmur-')
    review = payload.get('murmur_review') is True
    if bypass and not review and model != 'murmur-codex':
        mode = 'plain'
    boundary = None
    if voice_commands is not None and not bypass and not review and model != 'murmur-codex' and isinstance(users[0], str):
        recognized = voice_commands.recognize(users[0])
        boundary = TEXT_BOUNDARIES.get(recognized['action_id']) if recognized['recognized'] else None
    if boundary is not None:
        output, info = boundary, None
    else:
        output, info = prepare_translation(users[0], mode, review=review)
    delivery = queue_prompt(codex_command, output) if model == 'murmur-codex' else None
    result = {'object': 'chat.completion', 'model': model,
            'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': output},
                         'finish_reason': 'stop'}]}
    if info is not None:
        result['murmur_intent'] = info
    if delivery is not None:
        result['murmur_delivery'] = delivery
    return result


class BridgeControl:
    """One in-memory switch and the latest bridge result; never retain transcripts."""
    def __init__(self):
        self.lock = threading.Lock()
        self.enabled = True
        self.last = None

    def snapshot(self):
        with self.lock:
            return {'enabled': self.enabled, 'last': self.last}

    def set_enabled(self, enabled):
        if type(enabled) is not bool:
            raise ValueError('enabled must be true or false')
        with self.lock:
            self.enabled = enabled

    def record(self, route, result):
        with self.lock:
            self.last = {'route': route, 'result': result, 'time': time.time()}


class MurmurHTTPServer(ThreadingHTTPServer):
    def __init__(self, *args, **kwargs):
        voice_config_path = kwargs.pop('voice_config_path', None)
        self.control = BridgeControl()
        self.voice_commands = VoiceCommandSettings(voice_config_path)
        super().__init__(*args, **kwargs)


class HandyHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # No transcript logs; HTTP status and errors are visible to the client.
        pass

    def reply(self, status: int, data: dict):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/control/status' and hasattr(self.server, 'control'):
            self.reply(200, self.server.control.snapshot())
        elif self.path == '/control/voice-commands' and hasattr(self.server, 'voice_commands'):
            self.reply(200, self.server.voice_commands.snapshot())
        elif self.path == '/v1/models':
            self.reply(200, {'object': 'list', 'data': [{'id': model, 'object': 'model', 'owned_by': 'murmur'} for model in (*MODEL_IDS, *(('murmur-codex',) if getattr(self.server, 'codex_command', None) else ()))]})
        elif self.path in REVIEW_FILES:
            filename, content_type = REVIEW_FILES[self.path]
            try:
                body = (REVIEW_DIR / filename).read_bytes()
            except FileNotFoundError:
                self.reply(404, {'error': {'message': 'Voice Desk files are missing'}})
                return
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            self.wfile.write(body)
        else:
            self.reply(404, {'error': {'message': 'Unknown endpoint'}})

    def do_POST(self):
        control = getattr(self.server, 'control', None)
        voice_commands = getattr(self.server, 'voice_commands', None)
        if self.path == '/control/voice-commands' and voice_commands is not None:
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if length <= 0:
                    raise ValueError('Expected a JSON object')
                payload = json.loads(self.rfile.read(length).decode('utf-8'))
                if not isinstance(payload, dict):
                    raise ValueError('Expected a JSON object')
                result = voice_commands.update(
                    payload.get('selected_preset'), payload.get('phrases'),
                    reset=payload.get('reset') is True)
            except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
                self.reply(400, {'error': {'message': str(exc) or 'Invalid voice command settings'}})
                return
            self.reply(200, result)
            return
        if self.path == '/control/mode' and control is not None:
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if length <= 0:
                    raise ValueError('Expected body')
                payload = json.loads(self.rfile.read(length))
                control.set_enabled(payload['enabled'])
            except (ValueError, TypeError, KeyError):
                self.reply(400, {'error': {'message': 'Expected a JSON boolean enabled field'}})
                return
            self.reply(200, control.snapshot())
            return
        if self.path != '/v1/chat/completions':
            self.reply(404, {'error': {'message': 'Unknown endpoint'}})
            return
        route = 'direct'
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if length <= 0:
                raise ValueError('Expected a request body')
            payload = json.loads(self.rfile.read(length).decode('utf-8'))
            if isinstance(payload, dict):
                if payload.get('model') == 'murmur-codex':
                    route = 'queue'
                elif payload.get('murmur_review') is True:
                    route = 'review'
            bypass = control is not None and not control.snapshot()['enabled']
            result = complete(payload, getattr(self.server, 'codex_command', None), bypass=bypass,
                              voice_commands=getattr(self.server, 'voice_commands', None))
        except (OSError, subprocess.SubprocessError) as exc:
            if control:
                control.record(route, 'error')
            self.reply(502, {'error': {'message': f'Codex queue failed or timed out; inspect target before retrying: {exc}'}})
            return
        except (ValueError, TypeError, AttributeError) as exc:
            if control:
                control.record(route, 'error')
            self.reply(400, {'error': {'message': str(exc)}})
            return
        self.reply(200, result)
        if control:
            raw = next(m['content'] for m in payload['messages'] if isinstance(m, dict) and m.get('role') == 'user')
            output = result['choices'][0]['message']['content']
            if route == 'queue':
                outcome = result.get('murmur_delivery', {}).get('status', 'error')
            elif payload['model'] == 'murmur-plain' or (bypass and route == 'direct'):
                outcome = 'raw'
            elif result.get('murmur_intent', {}).get('status') in ('untranslatable', 'partial'):
                outcome = 'reference'
            else:
                outcome = 'prepared' if output != raw else 'unchanged'
            control.record(route, outcome)


def open_review(url: str) -> None:
    """Open a compact Edge app window on Windows; otherwise use the default browser."""
    if os.name == 'nt':
        for variable in ('ProgramFiles(x86)', 'ProgramFiles', 'LOCALAPPDATA'):
            directory = os.environ.get(variable)
            if not directory:
                continue
            edge = Path(directory) / 'Microsoft' / 'Edge' / 'Application' / 'msedge.exe'
            if edge.is_file():
                try:
                    subprocess.Popen([str(edge), f'--app={url}', '--window-size=1050,700'])
                    return
                except OSError:
                    continue
    try:
        webbrowser.open(url)
    except webbrowser.Error:
        # The service still runs; the printed URL remains usable.
        pass


def main():
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=7335)
    parser.add_argument('--open-control', action='store_true', help='Open the always-on-top Murmur control window')
    parser.add_argument('--open-review', action='store_true', help='Open the Voice Desk after binding the local server')
    parser.add_argument('--codex-thread', help='Existing Codex session UUID or exact name')
    parser.add_argument('--codex-wsl-distro')
    parser.add_argument('--codex-executable')
    parser.add_argument('--codex-cd', help='Working directory in the target Codex environment')
    parser.add_argument('--codex-resume', action='store_true')
    parser.add_argument('--mode', choices=('direct', 'engineering'), default='direct',
                        help='Translation mode for --dispatch-text (HTTP models are unchanged)')
    parser.add_argument('--dispatch-text', help='Prepare one explicit text request; queue only with --codex-thread')
    parser.add_argument('--dry-run-codex', action='store_true', help='Print the queue arguments without executing them')
    args = parser.parse_args()
    command = None
    if args.codex_thread:
        command = codex_command_for(args.codex_thread, executable=args.codex_executable,
                                    wsl_distro=args.codex_wsl_distro, cd=args.codex_cd,
                                    resume=args.codex_resume)
    if args.dry_run_codex and (args.dispatch_text is None or not command):
        parser.error('--dry-run-codex requires --dispatch-text and --codex-thread')
    if args.dispatch_text is not None:
        output = prepare_translation(args.dispatch_text, 'direct' if args.mode == 'direct' else 'skills',
                                     review=args.mode == 'engineering')[0]
        if args.dry_run_codex:
            print(json.dumps([*command, '--message', output], ensure_ascii=True))
        elif command:
            queue_prompt(command, output)
        else:
            print(output)
        return
    if command:
        # Probe the same executable and WSL target without targeting a session.
        probe = command[:command.index('--thread')] + ['--help']
        try:
            subprocess.run(probe, check=True, timeout=15, capture_output=True)
        except (OSError, subprocess.SubprocessError) as exc:
            parser.error(f'Codex queue unavailable: {exc}')
    # Local desktop integration; no remote hosting configuration is needed.
    with MurmurHTTPServer(('127.0.0.1', args.port), HandyHandler) as server:
        server.codex_command = command
        print(f'Murmur listening at http://127.0.0.1:{server.server_port}/v1', flush=True)
        review_url = f'http://127.0.0.1:{server.server_port}/review'
        print(f'Voice Desk: {review_url}', flush=True)
        if args.open_control:
            try:
                subprocess.Popen([sys.executable, str(Path(__file__).with_name('handy_control.py')),
                                  '--port', str(server.server_port)])
            except OSError as exc:
                print(f'Control window unavailable: {exc}', file=sys.stderr)
        if args.open_review:
            open_review(review_url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
