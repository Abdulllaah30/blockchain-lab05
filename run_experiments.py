#!/usr/bin/env python3
"""Results table, chart and averages for Lab 05."""
import hashlib, json, re, subprocess, sys
import matplotlib.pyplot as plt

runs = [(1, 'C-001'), (2, 'C-001'), (3, 'C-010'), (3, 'C-011'), (3, 'C-012'), (4, 'C-001')]
labels, attempts = [], []
print('RESULTS TABLE')
print(f"{'Difficulty':<11}{'Data':<7}{'Nonce':>8}{'Attempts':>10}{'Time (s)':>10}")
for d, cert in runs:
    out = subprocess.run([sys.executable, 'solution.py', '--difficulty', str(d),
                          '--data', f'issue certificate {cert}'],
                         capture_output=True, text=True, check=True).stdout
    nonce, tries, secs = re.search(r'nonce=(\d+) attempts=(\d+) elapsed=([\d.]+)s', out).groups()
    print(f'{d:<11}{cert:<7}{nonce:>8}{tries:>10}{secs:>10}')
    labels.append(f'd={d}\n{cert}')
    attempts.append(int(tries))


def count(data, difficulty):
    nonce = 0
    while True:
        header = {'height': 7, 'previous_hash': 'abc123', 'data': data, 'nonce': nonce}
        if hashlib.sha256(json.dumps(header, sort_keys=True).encode()).hexdigest().startswith('0'*difficulty):
            return nonce + 1
        nonce += 1


print('\nAVERAGE ATTEMPTS OVER 20 DIFFERENT HEADERS')
for d in (1, 2, 3, 4):
    avg = sum(count(f'issue certificate T-{i}', d) for i in range(20)) / 20
    print(f'difficulty {d}: {avg:>9.0f}   (expected about {16**d})')

plt.figure(figsize=(8, 4))
plt.bar(labels, attempts)
plt.yscale('log')
plt.ylabel('Attempts (log scale)')
plt.title('Proof of Work: attempts per run')
plt.tight_layout()
plt.savefig('results_chart.png', dpi=120)
plt.show()
