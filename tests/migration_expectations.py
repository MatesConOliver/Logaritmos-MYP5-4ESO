"""Expected v9 preparation state for profiles predating mock exams."""


def migrated_prep(profile):
    count = sum(bool(r['order']) for r in profile['records'])
    misses = [[r['key'], count, 0] for r in profile['records'] if r['error'] and not r['order']]
    return dict(history=[], draft=None, run=None, misses=misses)
