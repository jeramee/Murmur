"""Local, editable exact-expression references; no inference service required."""
import os
import sys
from pathlib import Path
from xqc import convert, interpretations

ROOT = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1]))
REFERENCE = ROOT / 'references' / 'intent_reference.md'
GUIDE = ROOT / 'docs' / 'murmur-intent-reference.md'
_data_dir = os.environ.get('MURMUR_DATA_DIR')
if _data_dir:
    USER_VOCABULARY = Path(_data_dir).expanduser() / 'user_vocabulary.md'
elif getattr(sys, 'frozen', False):
    USER_VOCABULARY = Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData' / 'Local')) / 'Murmur' / 'user_vocabulary.md'
else:
    USER_VOCABULARY = Path(__file__).resolve().parents[1] / 'references' / 'user_vocabulary.md'
USER_HEADER = ('# Murmur personal vocabulary\n\n'
               'Exact entries use - expression => meaning. Context-specific guidance uses '
               '* expression | context => meaning and is interpreted by the receiving AI.\n')


def normalize(text):
    return ' '.join(text.strip().rstrip('.!').casefold().split())


def resolve(text, path=None):
    """Return conservative interpretation and provenance, not a confidence score."""
    direct = convert(text, 'direct')
    paths = [path] if path is not None else [REFERENCE, GUIDE, USER_VOCABULARY]
    matches = set()
    available = False
    personal_match = False
    contextual_match = False
    for source in paths:
        try:
            rows = source.read_text(encoding='utf-8-sig').splitlines()
        except (OSError, UnicodeError):
            continue
        available = True
        for row in rows:
            if row.startswith('- ') and ' => ' in row:
                phrase, meaning = row[2:].split(' => ', 1)
                if normalize(phrase) == normalize(text) and meaning.strip():
                    matches.add(meaning.strip())
                    personal_match = personal_match or source == USER_VOCABULARY
            elif source == USER_VOCABULARY and row.startswith('* ') and ' => ' in row:
                key, meaning = row[2:].split(' => ', 1)
                if ' | ' in key:
                    phrase, context = key.split(' | ', 1)
                    contextual_match = contextual_match or (
                        normalize(phrase) == normalize(text) and bool(context.strip() and meaning.strip()))
    if contextual_match:
        return text, {'status': 'unresolved', 'detail': 'Context-specific personal vocabulary; consult the reference before interpreting.'}
    if direct != text:
        return direct, {'status': 'translated', 'detail': 'Existing XQC translation; review retained wording and targets.'}
    if not available:
        return text, {'status': 'unresolved', 'detail': 'Reference unavailable; original retained.'}
    if len(matches) == 1:
        detail = 'Exact expression matched in personal vocabulary.' if personal_match else 'Exact expression matched in the local intent references.'
        return matches.pop(), {'status': 'reference', 'detail': detail}
    if len(matches) > 1:
        return text, {'status': 'unresolved', 'detail': 'Conflicting reference meanings; original retained.'}
    hints = interpretations(text)
    return text, {'status': 'unresolved', 'detail': 'No exact reference match; original retained.' + (' Known vocabulary: ' + '; '.join(f'{p}: {m}' for p, _, m in hints) if hints else '')}


def read_intent_reference():
    """Return the shipped references and optional personal vocabulary."""
    try:
        personal = USER_VOCABULARY.read_text(encoding='utf-8-sig')
    except FileNotFoundError:
        personal = USER_HEADER
    return GUIDE.read_text(encoding='utf-8') + '\n\n' + REFERENCE.read_text(encoding='utf-8') + '\n\n' + personal


def initialize_user_vocabulary():
    USER_VOCABULARY.parent.mkdir(parents=True, exist_ok=True)
    try:
        with USER_VOCABULARY.open('x', encoding='utf-8') as stream:
            stream.write(USER_HEADER)
    except FileExistsError:
        pass


def promote_expression(expression, meaning, *, personal=False, context=None):
    """Append a supplied meaning; personal entries never change shipped references."""
    expression, meaning = expression.strip(), meaning.strip()
    if not expression or not meaning or any(c in expression + meaning for c in '\r\n') or ' => ' in expression or ' | ' in expression:
        raise ValueError('Supply a single-line expression and meaning')
    if context is not None:
        context = context.strip()
        if not personal or not context or any(c in context for c in '\r\n') or ' => ' in context or ' | ' in context:
            raise ValueError('Supply a single-line context for a personal entry')
    existing_meanings = set()
    for row in read_intent_reference().splitlines():
        if context is None and row.startswith('- ') and ' => ' in row:
            phrase, existing = row[2:].split(' => ', 1)
            if normalize(phrase) == normalize(expression):
                existing_meanings.add(existing.strip())
        elif context is not None and row.startswith('* ') and ' => ' in row:
            key, existing = row[2:].split(' => ', 1)
            if ' | ' in key:
                phrase, old_context = key.split(' | ', 1)
                if normalize(phrase) == normalize(expression) and normalize(old_context) == normalize(context):
                    existing_meanings.add(existing.strip())
    if existing_meanings:
        if existing_meanings == {meaning}:
            return 'Already present'
        raise ValueError('Conflicting reference meaning; edit the reference explicitly')
    if personal:
        if context is None:
            direct = convert(expression, 'direct')
            if direct != expression:
                if normalize(direct) == normalize(meaning):
                    return 'Already resolved by existing XQC rules'
                raise ValueError('Existing XQC conversion takes precedence; use a contextual entry instead')
        initialize_user_vocabulary()
        row = f'* {expression} | {context} => {meaning}' if context is not None else f'- {expression} => {meaning}'
        with USER_VOCABULARY.open('a', encoding='utf-8') as stream:
            stream.write(f'\n{row}\n')
        return 'Added to references/user_vocabulary.md'
    with GUIDE.open('a', encoding='utf-8') as stream:
        stream.write(f'\n- {expression} => {meaning}\n')
    return 'Added to docs/murmur-intent-reference.md'


def learn_expression(expression, meaning, context=None):
    return promote_expression(expression, meaning, personal=True, context=context)



def forget_expression(expression, context=None):
    """Remove explicitly selected personal entries only."""
    expression = expression.strip()
    if not expression or any(c in expression for c in '\r\n'):
        raise ValueError('Supply a single-line expression')
    if context is not None:
        context = context.strip()
        if not context or any(c in context for c in '\r\n'):
            raise ValueError('Supply a single-line context')
    try:
        rows = USER_VOCABULARY.read_text(encoding='utf-8-sig').splitlines(keepends=True)
    except FileNotFoundError:
        return 'Not present'
    retained, removed = [], 0
    for row in rows:
        line = row.rstrip('\r\n')
        selected = False
        if context is None and line.startswith('- ') and ' => ' in line:
            selected = normalize(line[2:].split(' => ', 1)[0]) == normalize(expression)
        elif context is not None and line.startswith('* ') and ' => ' in line:
            key = line[2:].split(' => ', 1)[0]
            if ' | ' in key:
                phrase, old_context = key.split(' | ', 1)
                selected = normalize(phrase) == normalize(expression) and normalize(old_context) == normalize(context)
        if selected:
            removed += 1
        else:
            retained.append(row)
    if not removed:
        return 'Not present'
    USER_VOCABULARY.write_text(''.join(retained), encoding='utf-8')
    return f'Removed {removed} personal entry(s)'


def list_personal_vocabulary():
    """List learned definitions without changing personal or shipped references."""
    try:
        rows = USER_VOCABULARY.read_text(encoding='utf-8-sig').splitlines()
    except FileNotFoundError:
        return 'No personal vocabulary entries'
    entries = []
    for row in rows:
        if row.startswith('- ') and ' => ' in row[2:] and not row[2:].startswith('=> '):
            phrase, meaning = row[2:].split(' => ', 1)
            if phrase.strip() and meaning.strip() and phrase.strip() != '=>':
                entries.append(row)
        elif row.startswith('* ') and ' => ' in row:
            key, meaning = row[2:].split(' => ', 1)
            if ' | ' in key:
                phrase, context = key.split(' | ', 1)
                if phrase.strip() and context.strip() and meaning.strip():
                    entries.append(row)
    return '\n'.join(entries) if entries else 'No personal vocabulary entries'


def update_personal_vocabulary(expression, meaning, context=None):
    """Replace exactly one existing personal meaning; never create a new entry."""
    expression, meaning = expression.strip(), meaning.strip()
    if not expression or not meaning or any(c in expression + meaning for c in '\r\n') or ' => ' in expression or ' | ' in expression:
        raise ValueError('Supply a single-line expression and meaning')
    if context is not None:
        context = context.strip()
        if not context or any(c in context for c in '\r\n') or ' => ' in context or ' | ' in context:
            raise ValueError('Supply a single-line context')
    try:
        original = USER_VOCABULARY.read_text(encoding='utf-8-sig')
    except FileNotFoundError:
        return 'Not present'
    lines = original.splitlines(keepends=True)
    matches = []
    for index, line in enumerate(lines):
        body = line.rstrip('\r\n')
        if context is None and body.startswith('- ') and ' => ' in body:
            phrase, previous = body[2:].split(' => ', 1)
            selected = normalize(phrase) == normalize(expression) and bool(previous.strip())
        elif context is not None and body.startswith('* ') and ' => ' in body:
            key, previous = body[2:].split(' => ', 1)
            selected = False
            if ' | ' in key:
                phrase, old_context = key.split(' | ', 1)
                selected = normalize(phrase) == normalize(expression) and normalize(old_context) == normalize(context) and bool(previous.strip())
        else:
            selected = False
        if selected:
            matches.append((index, body.split(' => ', 1)[0], previous.strip()))
    if not matches:
        return 'Not present'
    if len(matches) != 1:
        raise ValueError('Multiple matching personal entries; resolve duplicates before updating')
    index, key, previous = matches[0]
    if previous == meaning:
        return 'Already present'
    ending = lines[index][len(lines[index].rstrip('\r\n')):]
    lines[index] = key + ' => ' + meaning + ending
    USER_VOCABULARY.write_text(''.join(lines), encoding='utf-8')
    return 'Updated personal vocabulary'


def export_personal_vocabulary(destination):
    """Export the personal Markdown file verbatim without changing its source."""
    destination = Path(destination).expanduser().absolute()
    if destination == USER_VOCABULARY.resolve():
        raise ValueError('Export destination must differ from the personal vocabulary file')
    try:
        content = USER_VOCABULARY.read_bytes()
    except FileNotFoundError:
        raise ValueError('Personal vocabulary does not exist; run init first') from None
    # Exclusive creation prevents accidental replacement of an existing export.
    with destination.open('xb') as stream:
        stream.write(content)
    return str(destination)


def import_personal_vocabulary(source):
    """Merge new personal definitions; abort on conflicts without changing the destination."""
    source = Path(source).expanduser().resolve()
    if source == USER_VOCABULARY.resolve():
        raise ValueError('Import source must differ from the personal vocabulary file')

    def entries(content):
        parsed = {}
        for row in content.splitlines():
            if row.startswith('- ') and ' => ' in row:
                expression, meaning = row[2:].split(' => ', 1)
                context = None
            elif row.startswith('* ') and ' => ' in row and ' | ' in row:
                key, meaning = row[2:].split(' => ', 1)
                expression, context = key.split(' | ', 1)
            else:
                continue
            if (not expression.strip() or not meaning.strip() or
                    ' | ' in expression or ' => ' in expression or
                    (context is not None and (not context.strip() or ' | ' in context or ' => ' in context))):
                raise ValueError('Invalid vocabulary entry in import')
            key = (normalize(expression), normalize(context) if context is not None else None)
            if key in parsed and parsed[key][1] != meaning.strip():
                raise ValueError('Conflicting duplicate entries in vocabulary')
            parsed[key] = (row, meaning.strip())
        return parsed

    incoming = source.read_text(encoding='utf-8-sig')
    try:
        current = USER_VOCABULARY.read_text(encoding='utf-8-sig')
    except FileNotFoundError:
        current = USER_HEADER
    old = entries(current)
    new = entries(incoming)
    additions = []
    for key, (row, meaning) in new.items():
        if key in old:
            if old[key][1] != meaning:
                raise ValueError('Conflicting personal vocabulary entry; no changes made')
        else:
            # A direct XQC conversion already owns the exact expression.
            if key[1] is None:
                expression = row[2:].split(' => ', 1)[0]
                direct = convert(expression, 'direct')
                if direct != expression and normalize(direct) != normalize(meaning):
                    raise ValueError('Existing XQC conversion conflicts; no changes made')
            additions.append(row)
    if not additions:
        return 'No new personal vocabulary entries'
    USER_VOCABULARY.parent.mkdir(parents=True, exist_ok=True)
    separator = '' if current.endswith('\n') else '\n'
    updated = current + separator + '\n'.join(additions) + '\n'
    USER_VOCABULARY.write_text(updated, encoding='utf-8')
    return f'Imported {len(additions)} personal entry(s)'


def main():
    import argparse
    import sys
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description='Read or extend Murmur personal vocabulary.')
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('init', help='Create the personal file if absent; preserve existing content')
    sub.add_parser('read', help='Read shared reference and personal vocabulary')
    sub.add_parser('list', help='List learned personal definitions')
    learn = sub.add_parser('learn', help='Store an established user-specific meaning')
    learn.add_argument('expression')
    learn.add_argument('meaning')
    learn.add_argument('--context')
    update = sub.add_parser('update', help='Correct one existing personal definition')
    update.add_argument('expression')
    update.add_argument('meaning')
    update.add_argument('--context')
    export = sub.add_parser('export', help='Export personal vocabulary as Markdown without overwriting')
    export.add_argument('destination', help='Destination .md file path')
    importer = sub.add_parser('import', help='Merge new entries from a Markdown export; reject conflicts')
    importer.add_argument('source', help='Existing vocabulary Markdown export')
    forget = sub.add_parser('forget', help='Remove a personal definition')
    forget.add_argument('expression')
    forget.add_argument('--context')
    args = parser.parse_args()
    try:
        if args.action == 'init':
            initialize_user_vocabulary()
            print(USER_VOCABULARY)
        elif args.action == 'read':
            print(read_intent_reference())
        elif args.action == 'list':
            print(list_personal_vocabulary())
        elif args.action == 'update':
            print(update_personal_vocabulary(args.expression, args.meaning, args.context))
        elif args.action == 'export':
            print(export_personal_vocabulary(args.destination))
        elif args.action == 'import':
            print(import_personal_vocabulary(args.source))
        elif args.action == 'forget':
            print(forget_expression(args.expression, args.context))
        else:
            print(learn_expression(args.expression, args.meaning, args.context))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
