from datetime import datetime


DATE = datetime.strptime("2025/01/30", "%y/%m/%d")

dayMS = 86400000
hourMS = 3600000
minMS = 60000
# // starting with ' ' makes indexing easier
weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
Months = [' ', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December', 'Xtra']
xtraYears = [1970, 1976, 1981, 1987, 1992, 1998, 2004, 2009, 2015, 2020, 2026, 2032, 2037, 2043, 2048, 2054, 2060, 2065, 2071, 2076, 2082, 2088, 2093, 2099, 2105, 2111, 2116, 2122, 2128, 2133, 2139, 2144, 2150, 2156, 2161, 2167, 2172, 2178, 2184, 2189, 2195]

xtraBool = False

diffMS = DATE.microsecond() - datetime.strptime("2018/01/01", "%y/%m/%d").microsecond()

diffMS /= 1000

diffDays = (diffMS / dayMS) - (diffMS / dayMS) % 1
diffMS = diffMS % dayMS
diffHours = diffMS / hourMS - (diffMS / hourMS) % 1
diffMS = diffMS % hourMS
diffMinute = diffMS / minMS


if diffMinute < 0:
    diffMinute += 60
    diffHours -= 1

if diffHours < 0:
    diffHours += 24
    diffDays -= 1

while diffDays < 0:
    year -= 1
    if year in xtraYears:
        diffDays += 371
    else:
        diffDays += 364

if year in xtraYears:
    xtraBool = True

"""
let base = '01/01/2018';
let year = 2018;
let month = 1;
let day = 1;
let xtraBool = 0;
let thirdM = 0;

let hours = parseInt(time);
let mins = parseInt(time.substring(3,5));



var diffMS;
diffMS = Date.parse(date) + isDST(date) * hourMS + date.getTimezoneOffset() *minMS - Date.parse(base);

let diffDays = (diffMS / dayMS) - (diffMS / dayMS) % 1;
diffMS = diffMS % dayMS;
let diffHours = diffMS / hourMS - (diffMS/ hourMS) % 1;
diffMS = diffMS % hourMS;
let diffMinute = diffMS / minMS;

if (diffMinute < 0) {
    diffMinute += 60;
    diffHours -= 1;
}

if (diffHours < 0) {
    diffHours += 24;
    diffDays -= 1;
}
while (diffDays < 0){
    year -= 1;
    if (xtraYears.includes(year)){
        diffDays += 371;
    } else {
        diffDays += 364;
    }
}
if (xtraYears.includes(year)){
    xtraBool=1;
}
while (diffDays > 0){
    if (diffDays >= 364 + 7 * xtraBool){
        diffDays -= 364 + 7 * xtraBool
        year += 1;
        if (xtraYears.includes(year)){
            xtraBool = 1;
        } else{
            xtraBool = 0;
        }
    } else if(diffDays > 91){
        diffDays -= 91;
        month += 3;
    } else if (diffDays >= 30 + thirdM){
        diffDays -= 30 + thirdM;
        month +=1;
        if (month % 3 == 0){
            thirdM = 1;
        } else {
            thirdM = 0;
        }
    } else{
        diffDays -= 1;
        day += 1;
    }
}

let dayNum = day + (month-1)*30 + (month-1) / 3 ;

let dayName = weekdays[(dayNum - 1) % 7 - dayNum%1];

document.getElementById("outDate").innerHTML = " " + dayName +" " +  Months[month] + " " + day + " " + year;


"""

