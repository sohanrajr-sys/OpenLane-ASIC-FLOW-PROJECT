import re
import pandas as pd

def parse_timing_report(rpt_file):
    delays, slacks = [], []
    with open(rpt_file, 'r') as f:
        for line in f:
            m = re.search(r'path delay:\s*([\d\.]+)', line)
            if m:
                delays.append(float(m.group(1)))
            s = re.search(r'slack:\s*([\-\d\.]+)', line)
            if s:
                slacks.append(float(s.group(1)))
    return pd.DataFrame({'delay': delays, 'slack': slacks})

df = parse_timing_report('runs/my_design/reports/sta/my_design.max.rpt')
