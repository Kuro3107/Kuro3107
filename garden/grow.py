import json, subprocess, math
from datetime import date, timedelta, datetime, timezone
from pathlib import Path

root = Path(__file__).parent
today = datetime.now(timezone.utc).date()
def gh(*args):
    return json.loads(subprocess.check_output(['gh','api',*args]))

def collect():
    days = {}
    for year in range(2021,today.year+1):
        end = min(today,date(year,12,31))
        query = '''{ user(login:"Kuro3107"){ contributionsCollection(from:"%s-01-01T00:00:00Z",to:"%sT23:59:59Z"){
        contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }''' % (year,end)
        weeks = gh('graphql','-f','query='+query)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
        for week in weeks:
            for d in week['contributionDays']:
                if d['contributionCount']:
                    days[date.fromisoformat(d['date'])] = d['contributionCount']
    def prs(extra):
        data = gh('-X','GET','search/issues','-f','q=is:public author:Kuro3107 is:pr '+extra,'-f','per_page=1')
        if data['incomplete_results']:
            raise RuntimeError('Incomplete PR count')
        return data['total_count']
    return days, prs(''), prs('is:merged')

def progress(days, opened, merged, previous=0):
    run = bonus = 0
    for d in sorted(days):
        run = run+1 if d-timedelta(days=1) in days else 1
        bonus += {7:50,30:300}.get(run,0)
    idle = (today-max(days,default=today)).days
    xp = max(previous,5*sum(days.values())+10*len(days)+15*opened+25*merged+bonus)
    level = min(100,1+math.isqrt(xp//3))
    return dict(xp=xp, level=level, streak=run if idle<=1 else 0, idle=min(15,idle), contributions=sum(days.values()))

if __name__=='__main__':
    from scene import draw
    path = root/'state.json'
    state = progress(*collect(),previous=json.loads(path.read_text())['xp'] if path.exists() else 0)
    print(state)
    for night in [False,True]:
        frames = [draw(state,night,i,today) for i in range(12)]
        frames[0].save(root/('night.gif' if night else 'day.gif'),save_all=True,append_images=frames[1:],duration=180,loop=0)
    path.write_text(json.dumps(state,indent=2)+'\n')
