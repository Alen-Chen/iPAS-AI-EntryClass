#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""README 進度表同步工具

掃描 repo 根目錄的章節檔案，自動核對並更新 README.md 中
「內容地圖與撰寫進度」的章節連結、狀態（✅／⬜）與完成度計數，
以及頂部的 Chapters 徽章。

用法：
    python3 tools/sync_progress.py          # 寫入 README.md
    python3 tools/sync_progress.py --check  # 只檢查差異，有差異時 exit 1（可用於 CI）
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, 'README.md')
TOTAL = 16

CN_NUM = {
    '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8,
    '九': 9, '十': 10, '十一': 11, '十二': 12, '十三': 13, '十四': 14,
    '十五': 15, '十六': 16,
}

BADGE = ('[![Chapters](https://img.shields.io/badge/'
         '%E7%AB%A0%E7%AF%80-{n}%2F32-blue)'
         '](#%E5%86%85%E5%AE%B9%E5%9C%B0%E5%9C%96%E8%88%87%E6%92%B0%E5%AF%AB%E9%80%B2%E5%BA%A6)')


def chapter_files(prefix):
    """回傳 {章節目號: 檔名}。"""
    found = {}
    for path in glob.glob(os.path.join(ROOT, '%s_第*章*.md' % prefix)):
        name = os.path.basename(path)
        m = re.match('%s_第(.+?)章_.*\\.md$' % re.escape(prefix), name)
        if not m:
            continue
        num = CN_NUM.get(m.group(1))
        if num:
            found[num] = name
    return found


def table_bounds(lines, heading):
    start = next(i for i, l in enumerate(lines) if l.startswith(heading))
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith('### ') or lines[i].startswith('## ')), len(lines))
    return start, end


def sync_table(lines, start, end, files):
    """更新一張 16 週進度表；回傳（完成數, 是否有變更）。

    支援兩種欄位格式：
      3 欄：| 週次 | 章節 | 狀態 |
      4 欄：| 週次 | 章節 | 主題 | 狀態 |
    """
    done, changed = 0, False
    for i in range(start, end):
        row = lines[i]
        if not row.startswith('| '):
            continue
        body, _, status = row.strip().strip('|').strip().rpartition(' | ')
        status = status.strip()
        parts = [p.strip() for p in body.split(' | ')]
        if len(parts) < 2 or not parts[0].isdigit():
            continue
        week = int(parts[0])
        title = re.sub(r'^\[|\]\([^)]*\)$', '', parts[1]).strip()
        topic = ' | '.join(parts[2:]) if len(parts) > 2 else None
        fname = files.get(week)
        if fname:
            done += 1
            linked = '[%s](%s)' % (title, fname)
            new_row = ('| %d | %s | %s | ✅ |' % (week, linked, topic) if topic
                       else '| %d | %s | ✅ |' % (week, linked))
        else:
            new_row = ('| %d | %s | %s | ⬜ |' % (week, title, topic) if topic
                       else '| %d | %s | ⬜ |' % (week, title))
        if row.strip() != new_row:
            lines[i] = new_row
            changed = True
    return done, changed


def sync_counter(lines, keyword, done):
    """更新「### 科目X …（n / 16 …）」計數。"""
    for i, line in enumerate(lines):
        if line.startswith('### ') and keyword in line:
            new = re.sub(r'（\d+\s*/\s*%d' % TOTAL, '（%d / %d' % (done, TOTAL), line)
            if new != line:
                lines[i] = new
                return True
            return False
    return False


def main():
    check = '--check' in sys.argv
    with open(README, encoding='utf-8') as fh:
        lines = fh.read().split('\n')

    changed, total_done = False, 0
    for heading, prefix, keyword in (
        ('### 科目一：', '科目一_參考書', '科目一'),
        ('### 科目二：', '科目二_參考書', '科目二'),
    ):
        files = chapter_files(prefix)
        start, end = table_bounds(lines, heading)
        done, ch = sync_table(lines, start, end, files)
        total_done += done
        changed |= ch
        changed |= sync_counter(lines, keyword, done)

    for i, line in enumerate(lines):
        if line.startswith('[![Chapters]'):
            new = BADGE.format(n=total_done)
            if line != new:
                lines[i] = new
                changed = True
            break

    if changed and not check:
        with open(README, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(lines))
    print('章節完成：%d / %d；README %s'
          % (total_done, TOTAL * 2, '有更新' if changed else '已是最新'))
    if changed and check:
        sys.exit(1)


if __name__ == '__main__':
    main()

