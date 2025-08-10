from datetime import date, timedelta

NYD = (1,1)
EPIPHANY = (1,6)
MAYDAY = (5,1)
NATIONALDAY = (6,6)
CHRISTMASEVE = (12,24)
CHRISTMASDAY = (12,25)
BOXINGDAY = (12,26)
NYE = (12,31)

def msd(year):
    d = date(year,6,20)
    while d.weekday() != 5:
        d += timedelta(days=1)
    return d

def asd(year):
    d = date(year,10,31)
    while d.weekday() != 5:
        d += timedelta(days=1)
    return d

def ascThursday(year):
    d = gea(year)
    return d + timedelta(weeks=5,days=4)

def whitSun(year):
    d = gea(year)
    return d + timedelta(weeks=7)



#formula for calculating easter sunday from year
def gea(year):
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    g = (8*b+13) // 25
    h = (19*a+b-d-g+15) % 30
    j = c // 4
    k = c % 4
    m = (a+11*h) // 319
    r = (2*e+2*j-k-h+m+32) % 7
    n = (h-m+r+90) // 25
    p = (h-m+r+n+19) % 32

    return date(year,n,p)



def allRedDays(year):
    dates = []
    # New Year's day
    dates.append(date(year,NYD[0],NYD[1]))

    # Epiphany
    dates.append(date(year,EPIPHANY[0],EPIPHANY[1]))

    # Easter days
    eS = gea(year)
    # Good Friday
    goodFriday = eS - timedelta(days=2)
    # Easter Monday
    easterMonday = eS + timedelta(days=1)
    dates.append(goodFriday)
    dates.append(easterMonday)

    # May Day
    dates.append(date(year,MAYDAY[0],MAYDAY[1]))

    # Ascension Thursday
    dates.append(ascThursday(year))

    # Sweden National Day
    dates.append(date(year,NATIONALDAY[0],NATIONALDAY[1]))

    # Saint John's Eve
    dates.append(msd(year) - timedelta(days=1))
    
    # Christmas days
    dates.append(date(year,CHRISTMASEVE[0],CHRISTMASEVE[1]))
    dates.append(date(year,CHRISTMASDAY[0],CHRISTMASDAY[1]))
    dates.append(date(year,BOXINGDAY[0],BOXINGDAY[1]))

    # New Year's Eve
    dates.append(date(year,NYE[0],NYE[1]))

    return dates


def isMonToFriday(date):
    return date.weekday() <=4

tiers = {
    1:[],
    2:[],
    3:[],
    4:[]
}

def addToTier(vacationDays,redDays,daysOff,t):
        item = {
        "vacation_days": vacationDays,
        "related_red_day": redDays,
        "consecutive_off_days": daysOff
        }

        tiers[t].append(item)

def thursday(date):
    vacationDay = date + timedelta(days=1)
    if vacationDay not in dates:

        addToTier([vacationDay],[date],4,1)

def tuesday(date):
    vacationDay = date - timedelta(days=1)
    if vacationDay not in dates:

        addToTier([vacationDay],[date],4,1)

def monday(date):
    vacationDay = date + timedelta(days=1)
    if vacationDay not in dates:

        addToTier([vacationDay],[date],4,4)

def friday(date):
    vacationDay = date - timedelta(days=1)
    if vacationDay not in dates:

        addToTier([vacationDay],[date],4,4)

def wednesday(date):
    tue = date - timedelta(days=1)
    mon = date - timedelta(days=2)
    thu = date + timedelta(days=1)
    fri = date + timedelta(days=2)

    if tue in dates and mon not in dates:
        addToTier([mon],[date,tue],5,2)
    elif mon in dates and tue not in dates:
        addToTier([tue],[date,mon],5,2)
        
    elif thu in dates and fri not in dates:
        addToTier([fri],[date,thu],5,2)
    elif fri in dates and thu not in dates:
        addToTier([thu],[date,fri],5,2)

    else:

        addToTier([mon,tue],[date],5,3)
        addToTier([thu,fri],[date],5,3)

year = int(input("Enter year:"))
dates = allRedDays(year)
vacationDays = int(input("Enter number of vacation days:"))
selectedSuggestions = []


for d in dates:
    if isMonToFriday(d):
        if d.weekday() == 3:
            thursday(d)
        elif d.weekday() == 1:
            tuesday(d)
        elif d.weekday() == 2:
            wednesday(d)
        elif d.weekday() == 0:
            monday(d)
        else:
            friday(d)

for tier in sorted(tiers.keys()):
    for suggestion  in tiers[tier]:
        n = len(suggestion["vacation_days"])

        if n > vacationDays:
            continue

        selectedSuggestions.append(suggestion)
        vacationDays -= n

        if vacationDays == 0:
            break
    
    if vacationDays == 0:
        break


selectedSuggestions.sort(key=lambda x: x["vacation_days"][0])

print("\n Recommended:")
for s in selectedSuggestions:
    for day in s["vacation_days"]:
        print(f"- Take off: {day.strftime('%Y-%m-%d (%A)')}")
    red_str = ", ".join(row.strftime('%Y-%m-%d') for row in s["related_red_day"])
    print(f"To extend red day(s): {red_str}")
    print(f"You get {s['consecutive_off_days']} consecutive days off\n")
