import urllib.request
import json

url = (
    'https://api.open-meteo.com/v1/forecast'
    '?latitude=18.24&longitude=109.51'
    '&daily=weathercode,temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max'
    '&timezone=Asia%2FShanghai'
    '&forecast_days=7'
)

WMO_DESC = {
    0: '晴天', 1: '基本晴朗', 2: '局部多云', 3: '阴天',
    45: '雾', 48: '结冰雾',
    51: '小毛毛雨', 53: '中毛毛雨', 55: '大毛毛雨',
    61: '小雨', 63: '中雨', 65: '大雨',
    71: '小雪', 73: '中雪', 75: '大雪',
    80: '小阵雨', 81: '中阵雨', 82: '大阵雨',
    95: '雷阵雨', 96: '雷阵雨夹小冰雹', 99: '雷阵雨夹大冰雹',
}

try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode())

    daily = data['daily']
    dates = daily['time']
    codes = daily['weathercode']
    tmax = daily['temperature_2m_max']
    tmin = daily['temperature_2m_min']
    precip = daily['precipitation_sum']
    wind = daily['windspeed_10m_max']

    target_dates = {'2026-06-16','2026-06-17','2026-06-18','2026-06-19','2026-06-20'}
    print('=' * 55)
    print('  三亚天气预报 (6月16日-20日)')
    print('=' * 55)
    for i, d in enumerate(dates):
        if d not in target_dates:
            continue
        desc = WMO_DESC.get(codes[i], '未知(' + str(codes[i]) + ')')
        rain_warn = '⚠️ 有雨' if precip[i] > 5 else ('☔ 小雨' if precip[i] > 0 else '☀️ 晴')
        wind_warn = '  🌬️ 风力较大(>4级)！' if wind[i] > 28 else ''
        print('日期: ' + d)
        print('天气: ' + desc + '  ' + rain_warn + wind_warn)
        print('温度: ' + str(tmin[i]) + 'C ~ ' + str(tmax[i]) + 'C')
        print('降雨: ' + str(precip[i]) + ' mm')
        print('最大风速: ' + str(wind[i]) + ' km/h')
        print('-' * 55)

except Exception as e:
    print('Error:', str(e))
