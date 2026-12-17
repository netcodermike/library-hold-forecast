import heapq

def analyze(data):
    times = list(data['returns'])
    holds,loan = data['holds'],data['loanDays']
    if not times or any(type(x) is not int or x<0 for x in times) or type(loan) is not int or loan<1:
        raise ValueError('Invalid copy returns or loan period')
    if not isinstance(holds,list) or any(not isinstance(x,str) or not x.strip() for x in holds):
        raise ValueError('Invalid hold queue')
    queue = [(day,i+1) for i,day in enumerate(times)]
    heapq.heapify(queue)
    schedule = []
    for name in holds:
        day,copy = heapq.heappop(queue)
        schedule.append({'hold':name,'day':day,'copy':copy})
        heapq.heappush(queue,(day+loan,copy))
    return {'nextAvailableDay': queue[0][0],
            'first':holds[0] if holds else None,'lastDay':schedule[-1]['day'] if holds else None,'schedule':schedule}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
