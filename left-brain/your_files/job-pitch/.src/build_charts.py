from pathlib import Path
import json
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path.home() / 'workspace/your_files/job-pitch'
SRC = ROOT / '.src'
MEDIA = SRC / 'media'
MEDIA.mkdir(parents=True, exist_ok=True)
data = json.loads((SRC / 'source_data.json').read_text())

NAVY = '#17324D'
TEAL = '#168C8C'
GOLD = '#D9A441'
RED = '#B74A4A'
INK = '#25313B'
PALE = '#EAF1F4'
MID = '#6B7785'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.titleweight': 'bold',
    'axes.titlesize': 15,
    'axes.labelsize': 9,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
})

# Chart 1: transparent quality outcomes.
fig, ax = plt.subplots(figsize=(9.6, 3.3), dpi=200)
labels = ['Passed', 'Failed', 'Capability gaps']
vals = [data['sqa_outcomes']['passing_tests'], data['sqa_outcomes']['failures'], data['sqa_outcomes']['documented_capability_gaps']]
colors = [TEAL, RED, GOLD]
bars = ax.barh(labels, vals, color=colors, height=0.54)
ax.invert_yaxis()
ax.set_xlim(0, 30)
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.grid(axis='x', alpha=.18)
ax.set_axisbelow(True)
ax.set_title('Observed automated-test outcomes', loc='left', color=NAVY, pad=12)
ax.set_xlabel('Number of recorded outcomes', color=MID)
for b, v in zip(bars, vals):
    ax.text(max(v + .45, .45), b.get_y() + b.get_height()/2, str(v), va='center', ha='left', weight='bold', color=INK)
for spine in ax.spines.values(): spine.set_visible(False)
fig.text(.01, .01, 'Source: Final Beta Test Report, September 18, 2026. Gaps were documented capability limits, not concealed as passes.', fontsize=7.5, color=MID)
fig.tight_layout(rect=(0, .08, 1, 1))
fig.savefig(MEDIA / 'sqa-outcomes.png', transparent=False, facecolor='white', bbox_inches='tight')
plt.close(fig)

# Chart 2: database integrity breadth.
fig, ax = plt.subplots(figsize=(9.6, 3.4), dpi=200)
labels = ['Monopoly card databases', 'Social platform databases']
checked = [data['database_integrity']['monopoly_card_databases'], data['database_integrity']['social_platform_databases']]
failed = [0, 0]
y = range(len(labels))
ax.barh(list(y), checked, color=TEAL, height=.48, label='Integrity check: OK')
ax.barh(list(y), failed, left=checked, color=RED, height=.48, label='Failed')
ax.set_yticks(list(y), labels)
ax.invert_yaxis()
ax.set_xlim(0, 45)
ax.grid(axis='x', alpha=.18)
ax.set_axisbelow(True)
ax.set_title('Database integrity scope: 45 checked, 45 OK', loc='left', color=NAVY, pad=12)
ax.set_xlabel('Databases checked', color=MID)
for i, v in enumerate(checked):
    ax.text(v + .5, i, str(v), va='center', weight='bold', color=INK)
for spine in ax.spines.values(): spine.set_visible(False)
fig.text(.01, .01, 'Source: Final Beta Test Report, September 18, 2026. Each database returned PRAGMA integrity_check = ok.', fontsize=7.5, color=MID)
fig.tight_layout(rect=(0, .08, 1, 1))
fig.savefig(MEDIA / 'database-integrity.png', transparent=False, facecolor='white', bbox_inches='tight')
plt.close(fig)

# Chart 3: evidence timeline with honest gap.
fig, ax = plt.subplots(figsize=(9.6, 3.1), dpi=200)
ax.set_xlim(0, 100); ax.set_ylim(-1, 1)
ax.hlines(0, 5, 95, color=PALE, linewidth=10, zorder=1)
pts = [8, 49, 89]
colors = [MID, GOLD, TEAL]
for x, c in zip(pts, colors):
    ax.scatter([x], [0], s=320, color=c, edgecolor='white', linewidth=2, zorder=3)
ax.text(8, .47, 'AGE 3', ha='center', va='bottom', weight='bold', color=NAVY, fontsize=11)
ax.text(8, -.34, 'Requested origin\nDetails not supplied', ha='center', va='top', color=MID, fontsize=8.5)
ax.text(49, .47, 'ONGOING', ha='center', va='bottom', weight='bold', color=NAVY, fontsize=11)
ax.text(49, -.34, 'Piano practice and\ncreative work; start date open', ha='center', va='top', color=MID, fontsize=8.5)
ax.text(89, .47, 'SEP 2026', ha='center', va='bottom', weight='bold', color=NAVY, fontsize=11)
ax.text(89, -.34, 'Dated technical portfolio\nand test evidence', ha='center', va='top', color=MID, fontsize=8.5)
ax.set_title('Evidence boundary for the requested lifetime history', loc='left', color=NAVY, pad=10)
ax.axis('off')
fig.text(.01, .01, 'This timeline distinguishes a requested starting point from records that can actually support employment claims.', fontsize=7.5, color=MID)
fig.tight_layout(rect=(0, .09, 1, 1))
fig.savefig(MEDIA / 'evidence-timeline.png', transparent=False, facecolor='white', bbox_inches='tight')
plt.close(fig)

print('charts built:', *(p.name for p in MEDIA.glob('*.png')))
