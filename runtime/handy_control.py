#!/usr/bin/env python3
"""Optional local Murmur control window. Handy still owns recording and insertion."""
import argparse
import json
import time
from urllib.request import Request, urlopen
import webbrowser

COLORS = {'prepared': '#a8ef93', 'reference': '#f4c568', 'unchanged': '#aeb8c9',
          'raw': '#aeb8c9', 'queued': '#a8ef93', 'accepted': '#a8ef93', 'error': '#ff9b9b'}
LABELS = {'prepared': 'Processed — returned to client', 'reference': 'Reference prompt — returned',
          'unchanged': 'Unchanged — returned', 'raw': 'Raw — returned unchanged',
          'queued': 'Codex queue accepted; execution unconfirmed',
          'accepted': 'Codex queue accepted; execution unconfirmed', 'error': 'Bridge request failed'}


def describe(snapshot):
    last = snapshot.get('last')
    if not last:
        return 'Waiting for a bridge request', '#aeb8c9'
    outcome = last['result']
    route = {'direct': 'Direct', 'review': 'Review', 'queue': 'Queue'}[last['route']]
    stamp = time.strftime('%H:%M:%S', time.localtime(last['time']))
    return f'{route} · {LABELS[outcome]}\n{stamp}', COLORS[outcome]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=7335)
    args = parser.parse_args()
    base = f'http://127.0.0.1:{args.port}'
    try:
        import tkinter as tk
        root = tk.Tk()
    except Exception as exc:
        parser.exit(1, f'Murmur control requires Python Tk and a desktop: {exc}\n')
    root.title('Murmur control')
    root.attributes('-topmost', True)
    root.resizable(False, False)
    bg = '#181d29'
    root.configure(bg=bg)
    panel = tk.Frame(root, bg=bg, padx=12, pady=10)
    panel.pack(fill='both', expand=True)
    tk.Label(panel, text='MURMUR  /  DIRECT DICTATION', bg=bg, fg='#dce4f5',
             font=('Segoe UI', 10, 'bold')).pack(anchor='w')
    active = tk.Label(panel, text='Connecting…', bg=bg, fg='#aeb8c9', font=('Segoe UI', 12, 'bold'))
    active.pack(anchor='w', pady=(4, 6))
    controls = tk.Frame(panel, bg=bg)
    controls.pack(anchor='w')
    last_label = tk.Label(panel, text='', bg=bg, fg='#aeb8c9', justify='left',
                          anchor='w', font=('Segoe UI', 10), width=47, height=2)
    last_label.pack(fill='x', pady=(8, 0))
    tk.Label(panel, text='Use Handy’s post-processing hotkey in your target app.',
             bg=bg, fg='#aeb8c9', font=('Segoe UI', 9)).pack(anchor='w')

    def call(path, data=None):
        request = Request(base + path, data=None if data is None else json.dumps(data).encode(),
                          headers={'Content-Type': 'application/json'})
        with urlopen(request, timeout=0.5) as reply:
            return json.load(reply)

    def render(snapshot):
        enabled = snapshot['enabled']
        active.configure(text='Murmur armed' if enabled else 'Raw pass-through',
                         fg='#a3caff' if enabled else '#aeb8c9')
        raw.configure(state='normal', bg='#3e4859' if not enabled else '#283141')
        murmur.configure(state='normal', bg='#385175' if enabled else '#283141')
        label, color = describe(snapshot)
        last_label.configure(text=label, fg=color)

    def offline():
        active.configure(text='Bridge offline', fg='#ff9b9b')
        raw.configure(state='disabled')
        murmur.configure(state='disabled')
        last_label.configure(text='Start handy_bridge.py; waiting to reconnect.', fg='#ff9b9b')

    def select(enabled):
        try:
            render(call('/control/mode', {'enabled': enabled}))
        except (OSError, ValueError, KeyError):
            offline()

    def button(text, command):
        item = tk.Button(controls, text=text, command=command, bg='#283141', fg='#ecf1fa',
                         activebackground='#455168', activeforeground='white', relief='flat',
                         padx=12, pady=5, font=('Segoe UI', 10))
        item.pack(side='left', padx=(0, 5))
        return item

    raw = button('Raw', lambda: select(False))
    murmur = button('Murmur', lambda: select(True))
    button('Voice Desk', lambda: webbrowser.open(base + '/review'))
    raw.configure(state='disabled')
    murmur.configure(state='disabled')

    def poll():
        try:
            render(call('/control/status'))
        except (OSError, ValueError, KeyError):
            offline()
        root.after(600, poll)

    poll()
    root.mainloop()


if __name__ == '__main__':
    main()
